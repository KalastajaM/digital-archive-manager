/** The address area of one document: drawn with Draw a box, moved on the page, removed,
 * and given back to the usual one. */
import { cleanup, fireEvent, screen, waitFor, within } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { MemoryRouter } from "react-router-dom";
import { afterEach, describe, expect, it } from "vitest";
import { mockFetch, renderWithProviders } from "../../test-utils";
import { FilePreview } from "../FilePreview";
import { AreaChange } from "./AreaChange";

const pdf = { drive_id: "d1", path: "##. Organize/a.pdf", ext: "pdf" };
const FOUND = { read: true, lines: [{ text: "Tiina Visser", box: [0.1, 0.1, 0.5, 0.2] }], unavailable: null };
const PEOPLE = {
  people: [{ name: "Tiina", match: ["Tiina Visser"] }],
  address_zone: [0.06, 0.1, 0.52, 0.3],
  default_address_zone: [0.06, 0.1, 0.52, 0.3],
  address_zone_set: false,
};
const AREA = "/api/files/d1/address-area";

afterEach(() => {
  cleanup();
});

const ADDRESS = { rule_id: "", index: 0, box: [0.06, 0.1, 0.52, 0.3], kind: "address", lines: [], matched: true, wins: false };
const RULE = {
  id: "card",
  file: "learned.yaml",
  learned: true,
  when: { text_contains: ["card"], filename_matches: null, folder_is: null, zones: [], person: null },
  then: { folder: "Cards", name: null, tags: [], tray: null, payee: null, collections: [] },
  person_zone: null,
  sender: null,
};

function setup(state: "general" | "document" | "none" = "general", { found = true, rule = false, byRule = false } = {}) {
  // what the server holds: the save changes what the next read gives
  let held = { state, box: state === "document" ? [0.1, 0.1, 0.5, 0.2] : null };
  const calls = mockFetch({
    "GET /api/files/d1/page1": { body: { read: true, lines: [], unavailable: null } },
    "POST /api/files/d1/page1/lines": { body: FOUND },
    "GET /api/settings/people": { body: PEOPLE },
    "PUT /api/settings/people": { body: PEOPLE },
    "GET /api/rules": { body: { rules: rule ? [RULE] : [], errors: [], state: { offer: true, declined: 0 } } },
    "PUT /api/rules/card": { body: { rules: [RULE], errors: [], state: { offer: true, declined: 0 } } },
    "GET /api/status": { body: { special_folders: { inbox: "##. Organize" } } },
    [`GET ${AREA}`]: () => ({ body: held }),
    [`PUT ${AREA}`]: (call: { body: { box: number[] | null } }) => {
      const box = call.body.box;
      held = box ? { state: "document", box } : { state: "none", box: null };
      return { body: held };
    },
    [`DELETE ${AREA}`]: () => {
      held = { state: "general", box: null };
      return { body: held };
    },
  } as never);
  renderWithProviders(
    <MemoryRouter>
      <FilePreview
        file={pdf}
        bar={<span>a.pdf</span>}
        boxTool={{
          suggestion: { name_source: "scan", folder_source: rule ? "rule:card" : null, areas: (found ? [{ ...ADDRESS, rule_id: byRule ? "card" : "" }] : []) as never },
        }}
      />
    </MemoryRouter>,
  );
  return { user: userEvent.setup(), calls };
}

async function draw() {
  const surface = await screen.findByTestId("box-surface");
  surface.getBoundingClientRect = () => ({ left: 0, top: 0, width: 200, height: 400, right: 200, bottom: 400, x: 0, y: 0 }) as DOMRect;
  fireEvent.pointerDown(surface, { clientX: 20, clientY: 40, button: 0 });
  fireEvent.pointerMove(surface, { clientX: 100, clientY: 120 });
  fireEvent.pointerUp(surface, { clientX: 100, clientY: 120 });
}

describe("the address area of one document", () => {
  it("removes it, so nobody is looked for on this document", async () => {
    const { user, calls } = setup();
    await user.click(screen.getByRole("button", { name: "Draw a box" }));
    const group = await screen.findByRole("group", { name: "Address area of this document" });
    expect(within(group).getByText("The box shows where dam found the address.")).toBeInTheDocument();
    await user.click(within(group).getByRole("button", { name: "No address area on this document" }));
    await waitFor(() => expect(calls.some((c) => c.method === "PUT" && c.url === AREA)).toBe(true));
    expect(calls.find((c) => c.method === "PUT" && c.url === AREA)?.body).toEqual({ box: null });
    expect(await within(group).findByText(/has no address area/)).toBeInTheDocument();
  });

  it("gives it back to the usual area", async () => {
    const { user, calls } = setup("none");
    await user.click(screen.getByRole("button", { name: "Draw a box" }));
    const group = await screen.findByRole("group", { name: "Address area of this document" });
    await user.click(within(group).getByRole("button", { name: "Let dam find the address" }));
    await waitFor(() => expect(calls.some((c) => c.method === "DELETE" && c.url === AREA)).toBe(true));
    expect(await within(group).findByText("The box shows where dam found the address.")).toBeInTheDocument();
  });

  it("a document without one says so without Draw a box, and can get the usual one back", async () => {
    setup("none");
    const group = await screen.findByRole("group", { name: "Address area of this document" });
    expect(within(group).getByRole("button", { name: "Let dam find the address" })).toBeInTheDocument();
  });

  it("a document without an address keeps quiet until Draw a box is on, then says so", async () => {
    const { user } = setup("general", { found: false });
    await screen.findByRole("button", { name: "Draw a box" });
    expect(screen.queryByRole("group", { name: "Address area of this document" })).toBeNull();
    await user.click(screen.getByRole("button", { name: "Draw a box" }));
    const group = await screen.findByRole("group", { name: "Address area of this document" });
    expect(within(group).getByText(/No address with a name from your People list/)).toBeInTheDocument();
    expect(within(group).queryByRole("button")).toBeNull();
  });

  it("gives the document's own area to all letters of the rule, with Undo", async () => {
    const { user, calls } = setup("document", { rule: true });
    await user.click(await screen.findByRole("button", { name: "Use it for all letters of rule card" }));
    expect(await screen.findByText("Address area saved for all letters of rule card.")).toBeInTheDocument();
    const saves = () => calls.filter((c) => c.method === "PUT" && c.url.startsWith("/api/rules/card"));
    expect(saves()[0].body).toMatchObject({ id: "card", person_zone: [0.1, 0.1, 0.5, 0.2] });
    // the document follows the rule again
    expect(calls.some((c) => c.method === "DELETE" && c.url === AREA)).toBe(true);
    await user.click(screen.getByRole("button", { name: "Undo" }));
    await waitFor(() => expect(saves()).toHaveLength(2));
    expect(saves()[1].body).toMatchObject({ person_zone: null });
    await waitFor(() =>
      expect(calls.find((c) => c.method === "PUT" && c.url === AREA)?.body).toEqual({ box: [0.1, 0.1, 0.5, 0.2] }),
    );
  });

  it("says when the area is a rule's", async () => {
    setup("general", { rule: true, byRule: true });
    expect(await screen.findByText("This document uses the address area of rule card.")).toBeInTheDocument();
  });

  it("without a rule it says how to use the area on similar documents", async () => {
    setup("document");
    expect(await screen.findByText(/make a rule for them first/)).toBeInTheDocument();
  });

  it("makes a drawn box this document's own area", async () => {
    const { user, calls } = setup();
    await user.click(screen.getByRole("button", { name: "Draw a box" }));
    await draw();
    const panel = await screen.findByRole("region", { name: "The boxes" });
    await user.click(await within(panel).findByRole("button", { name: "Address area for this document only" }));
    await waitFor(() => expect(calls.some((c) => c.method === "PUT" && c.url === AREA)).toBe(true));
    expect(calls.find((c) => c.method === "PUT" && c.url === AREA)?.body).toEqual({ box: [0.1, 0.1, 0.5, 0.3] });
  });
});

describe("moving the address area on a document", () => {
  const area = { rule_id: "", index: 0, box: [0.06, 0.1, 0.52, 0.3], kind: "address" as const, lines: [], matched: true, wins: false };

  function renderChange(document = false) {
    const calls = mockFetch({
      "GET /api/settings/people": { body: PEOPLE },
      "PUT /api/settings/people": { body: PEOPLE },
      [`PUT ${AREA}`]: { body: { state: "document", box: [0.1, 0.4, 0.5, 0.6] } },
      [`DELETE ${AREA}`]: { body: { state: "general", box: null } },
    } as never);
    renderWithProviders(<AreaChange driveId="d1" area={{ ...area, document }} box={[0.1, 0.4, 0.5, 0.6]} onClose={() => {}} />);
    return { user: userEvent.setup(), calls };
  }

  it("moves it on this document at once, without asking; Undo gives back the usual area", async () => {
    const { user, calls } = renderChange();
    expect(await screen.findByText("Address area moved on this document.")).toBeInTheDocument();
    expect(screen.queryByRole("dialog")).toBeNull();
    expect(calls.find((c) => c.method === "PUT" && c.url === AREA)?.body).toEqual({ box: [0.1, 0.4, 0.5, 0.6] });
    expect(calls.some((c) => c.url === "/api/settings/people" && c.method === "PUT")).toBe(false);
    await user.click(screen.getByRole("button", { name: "Undo" }));
    await waitFor(() => expect(calls.some((c) => c.method === "DELETE" && c.url === AREA)).toBe(true));
  });

  it("Undo on a document with its own area puts its earlier box back", async () => {
    const { user, calls } = renderChange(true);
    await user.click(await screen.findByRole("button", { name: "Undo" }));
    await waitFor(() => expect(calls.filter((c) => c.method === "PUT" && c.url === AREA)).toHaveLength(2));
    expect(calls.filter((c) => c.method === "PUT" && c.url === AREA)[1].body).toEqual({ box: area.box });
  });
});
