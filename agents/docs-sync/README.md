# Docs-sync agent

A [Claude Managed Agent](https://platform.claude.com/docs/en/managed-agents/overview) that
keeps the user guide, the technical reference and the README screenshots in step with the
app. After a merge to `main` that touches `frontend/src/` or the API, it reads what
changed, fixes the docs that no longer match, retakes the screenshots whose screen changed
(from the demo archive), and pushes the fix to a `docs-agent/<sha>` branch. The workflow
then opens a draft pull request for it. Most merges already update the docs, so a run that
changes nothing is normal.

It only works on this public repository and the made-up demo archive. It never sees a
real archive.

## How it fits together

| Piece | File | What it is |
| --- | --- | --- |
| Agent | `agent.md` | Model, tools and instructions (the Markdown body is the system prompt). Web search and fetch are off. |
| Environment | `environment.yaml` | Anthropic's cloud sandbox. Network limited to package registries and GitHub. |
| Trigger | `.github/workflows/docs-sync.yml` | Runs on a merge to `main` that touches the screens or the API, or by hand. |
| Runner | `run.py` | Starts one session, follows it, denies any call that needs approval, reads the agent's `result.json`. |
| IDs | `claude-lock.json` (repo root) | Written by `ant apply`. The runner reads the agent and environment IDs from it. |

One run:

1. The workflow starts `run.py` with the merged commit range.
2. `run.py` creates a session with the repository attached at the merged commit and a hard
   spend cap (default $5), then sends the kickoff message.
3. The agent works in its sandbox: reads the diff, edits the docs, builds and stages the
   demo, retakes shots, runs `Help.test.tsx`, commits, and pushes its branch.
4. It writes `/mnt/session/outputs/result.json` (branch, title, body, or "no changes").
5. The workflow checks that the branch changes only `docs/guide.md`, `docs/reference.md`,
   `README.md` and `docs/images/*.png`, then opens a draft PR and assigns it to you.

### Where the GitHub token goes

The session's repository resource takes the token. Anthropic's git proxy adds it to
`git` and GitHub requests for this repository after they leave the sandbox, so nothing
the agent runs can read it. The workflow uses the same token to open the PR (a PR opened
with the workflow's own `GITHUB_TOKEN` would not start CI).

## Setup (you)

These steps create resources in your Claude Console account and store secrets, so they
are yours to do.

1. **Console.** Sign in at [platform.claude.com](https://platform.claude.com). A separate
   workspace for this agent (say `dam-docs-sync`) with its own spend limit keeps its cost
   apart and makes the key easy to revoke.
2. **CLI.** Install `ant` (1.30 or newer) and sign in:
   ```sh
   brew install anthropics/tap/ant   # or see github.com/anthropics/anthropic-cli
   ant auth login                    # pick the workspace from step 1
   ```
3. **Create the agent and environment** from the repository root. The dry run prints the
   plan; check the workspace in its header.
   ```sh
   ant apply --dry-run -v agents/docs-sync/agent.md agents/docs-sync/environment.yaml
   ant apply agents/docs-sync/agent.md agents/docs-sync/environment.yaml
   ```
   Commit the `claude-lock.json` it writes. Creating them costs nothing; sessions do.
4. **GitHub token.** Create a
   [fine-grained personal access token](https://github.com/settings/personal-access-tokens/new):
   resource owner KalastajaM, only this repository, permissions **Contents: Read and
   write** and **Pull requests: Read and write** (Metadata read-only is added for you),
   expiry 90 days.
5. **API key.** In the Console, create an API key in the workspace from step 1.
6. **Repository secrets** (Settings → Secrets and variables → Actions):
   `ANTHROPIC_API_KEY` and `DOCS_AGENT_GITHUB_TOKEN`. Optionally a variable
   `DOCS_AGENT_BUDGET_CENTS` for a different cap per run (`500` is $5.00).
7. **Protect `main` from the token.** A token of yours can push wherever you can. The
   **Main Protection** ruleset blocks force-pushes and deletion only, so today a plain
   push to `main` would go through. Add **Require a pull request before merging** (and
   **Require status checks to pass** with `CI ok`) to that ruleset, with no bypass, so only
   a merged PR can change `main`.

Until both secrets exist, the workflow only prints a note and stops. It also refuses to
start the agent while `main` has no pull request rule.

## First run

Run it by hand against a merge you know changed the UI: Actions → **Docs sync** →
**Run workflow**, with `before` set to the commit before that merge. For example, #238
(the Activity Undo confirm) is `ad15f53`, so `before` is `ad15f53~1`. The log prints a
link to the session in the Console, where you can follow every step.

## Costs

Model tokens at list price (Claude Opus 5.5: $4 input, $20 output per million tokens),
plus $0.08 per hour of active session time. Each session has a hard cap
(`DOCS_AGENT_BUDGET_CENTS`, default $5): at the cap the session pauses, the run fails and
no PR is opened. The real cost per run is not measured yet; read it from the run's log
(`Usage: ...`) or the Console after the first runs, and lower the cap to fit.

## Data

Sessions (transcript, sandbox, outputs) are kept by Anthropic until deleted and are not
eligible for zero data retention. Here they hold only this public repository and the
demo archive. Delete old sessions in the Console when you no longer need them.

## Changing or stopping it

- Change the instructions or model: edit `agent.md`, run `ant apply` again, commit
  `claude-lock.json`. New runs use the new version.
- Pause it: disable the **Docs sync** workflow in Actions, or delete either secret.
- Narrower alternative: a token with **Contents: Read** only, with the agent writing a
  patch to `/mnt/session/outputs/` and the workflow pushing it. Not built; ask if wanted.

## Known limits

- The cloud sandbox has Linux Chromium, not Chrome on a Mac, so fonts differ from the
  current screenshots. The agent replaces a shot only when the screen changed, and says in
  the PR that it was taken on Linux. Retake on the Mac before merging if the look matters.
- The sandbox has Node 22 (the project's `.nvmrc` says 24; `package.json` allows 22).
- Any tool call the server cannot clear on its own is denied, since nobody watches the run.
  The agent mentions skipped steps in the PR body.
