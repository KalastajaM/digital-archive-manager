"""Start one docs-sync session for the commits just merged to main, follow it to the end
and print what the agent left in /mnt/session/outputs/result.json.

Run by .github/workflows/docs-sync.yml. It reads:

    ANTHROPIC_API_KEY         the Claude Console API key (an Actions secret)
    DOCS_AGENT_GITHUB_TOKEN   fine-grained token for this repository only (an Actions secret);
                              handed to the session's repository resource, never to the sandbox
    BEFORE, AFTER             the merged commit range (AFTER is checked out)
    BUDGET_CENTS              hard spend cap for the session, in US cents (default 500)
    GITHUB_OUTPUT             set by Actions: the branch and title are written there
    RESULT_BODY               file to write the pull request body to

The agent and environment IDs come from claude-lock.json, which `ant apply` writes.
Every call the server cannot decide on its own is denied: nobody watches a run.

    uv run --no-project --with "anthropic>=2.12" python agents/docs-sync/run.py
"""

import json
import os
import sys
import tempfile
import time
from pathlib import Path

import anthropic

ROOT = Path(__file__).resolve().parents[2]
REPO_URL = "https://github.com/KalastajaM/digital-archive-manager"
DEADLINE_S = 50 * 60  # the workflow's own timeout is 60 minutes


def lock_id(key: str) -> str:
    lock = json.loads((ROOT / "claude-lock.json").read_text())
    return lock["resources"][key]["id"]


def kickoff(before: str, after: str, branch: str) -> str:
    return (
        f"These commits were just merged to main: {before}..{after} "
        f"(the clone is checked out at {after}).\n"
        f"If the documentation needs changes, push them to the branch `{branch}`, "
        "created from that commit.\n"
        "Follow your instructions and finish by writing /mnt/session/outputs/result.json."
    )


def deny(client, session_id: str, event_id: str) -> None:
    client.beta.sessions.events.send(
        session_id=session_id,
        events=[{
            "type": "user.tool_confirmation",
            "tool_use_id": event_id,
            "result": "deny",
            "deny_message": "Nobody is watching this run to approve the call. Skip this "
            "step and mention it in the pull request body.",
        }],
    )


def settle_paused(client, session_id: str, answered: set[str]) -> None:
    """After a reconnect: deny any call still waiting for a decision."""
    confirmed = set()
    asks = []
    for event in client.beta.sessions.events.list(session_id=session_id):
        if event.type == "user.tool_confirmation":
            confirmed.add(event.tool_use_id)
        elif event.type in ("agent.tool_use", "agent.mcp_tool_use") and (
            getattr(event, "evaluated_permission", None) == "ask"
        ):
            asks.append(event.id)
    for event_id in asks:
        if event_id not in confirmed and event_id not in answered:
            deny(client, session_id, event_id)
            answered.add(event_id)


def follow(client, session_id: str, first_message: str) -> str:
    """Stream the session until it stops; return the stop reason."""
    answered: set[str] = set()
    sent = False
    start = time.monotonic()
    while time.monotonic() - start < DEADLINE_S:
        try:
            with client.beta.sessions.events.stream(session_id=session_id) as stream:
                if not sent:  # stream first, then send, so no early event is missed
                    client.beta.sessions.events.send(
                        session_id=session_id,
                        events=[{"type": "user.message",
                                 "content": [{"type": "text", "text": first_message}]}],
                    )
                    sent = True
                else:
                    settle_paused(client, session_id, answered)
                for event in stream:
                    if event.type == "agent.message":
                        for block in event.content:
                            if block.type == "text":
                                print(block.text, flush=True)
                    elif event.type in ("agent.tool_use", "agent.mcp_tool_use"):
                        if getattr(event, "evaluated_permission", None) == "ask":
                            print(f"[denied, needed approval] {event.name}", flush=True)
                            deny(client, session_id, event.id)
                            answered.add(event.id)
                    elif event.type == "session.error":
                        print(f"[session error] {event}", flush=True)
                    elif event.type == "session.status_idle":
                        reason = event.stop_reason.type
                        if reason != "requires_action":
                            return reason
                    elif event.type == "session.status_terminated":
                        return "terminated"
                    if time.monotonic() - start > DEADLINE_S:
                        break
        except (anthropic.APIConnectionError, anthropic.APITimeoutError) as e:
            print(f"[stream dropped, reconnecting] {e}", flush=True)
            time.sleep(5)
    return "deadline"


def read_result(client, session_id: str) -> dict | None:
    for _ in range(5):  # outputs show up a few seconds after the session goes idle
        files = client.beta.files.list(scope_id=session_id, betas=["managed-agents-2026-04-01"])
        for f in files.data:
            if f.filename == "result.json":
                with tempfile.TemporaryDirectory() as tmp:
                    path = Path(tmp) / "result.json"
                    client.beta.files.download(f.id).write_to_file(path)
                    return json.loads(path.read_text())
        time.sleep(3)
    return None


def main() -> int:
    after = os.environ["AFTER"]
    before = os.environ.get("BEFORE") or f"{after}~1"
    if set(before) == {"0"}:  # a new branch: no previous commit to compare with
        before = f"{after}~1"
    branch = f"docs-agent/{after[:7]}"
    budget = os.environ.get("BUDGET_CENTS", "500")

    client = anthropic.Anthropic()
    session = client.beta.sessions.create(
        agent=lock_id("./agents/docs-sync/agent.md"),
        environment_id=lock_id("./agents/docs-sync/environment.yaml"),
        title=f"Docs sync {before[:7]}..{after[:7]}",
        budget={"type": "limit", "max_list_cost": {"amount": budget, "currency": "USD"}},
        resources=[{
            "type": "github_repository",
            "url": REPO_URL,
            "authorization_token": os.environ["DOCS_AGENT_GITHUB_TOKEN"],
            "checkout": {"type": "commit", "sha": after},
        }],
    )
    print(f"Session {session.id}: https://platform.claude.com/sessions/{session.id}", flush=True)

    reason = follow(client, session.id, kickoff(before, after, branch))
    usage = client.beta.sessions.retrieve(session_id=session.id).usage
    print(f"Stopped: {reason}. Usage: {usage}", flush=True)
    if reason != "end_turn":
        print("The run did not finish normally; no pull request.", file=sys.stderr)
        return 1

    result = read_result(client, session.id)
    if result is None:
        print("The agent left no result.json; no pull request.", file=sys.stderr)
        return 1
    if not result.get("branch"):
        print(f"No changes needed: {result.get('reason', '')}")
        return 0
    if result["branch"] != branch:
        print(f"The agent pushed {result['branch']}, not {branch}; no pull request.",
              file=sys.stderr)
        return 1

    Path(os.environ["RESULT_BODY"]).write_text(result["body"])
    with open(os.environ["GITHUB_OUTPUT"], "a") as out:
        out.write(f"branch={branch}\n")
        out.write(f"title={result['title'].splitlines()[0]}\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
