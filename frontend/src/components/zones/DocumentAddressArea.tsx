/** The address area of the document on show: the address dam found, its own, or none, with
 * the way to remove it or to go back to the one dam finds. Shown while the areas are shown or
 * Draw a box is on (``open``), and always when the document has none, so it can get one back.
 * A box drawn with Draw a box gives the document its own (``BoxPanel``); moving the box on the
 * page moves this document's own. An own area can be given to all the letters of the rule
 * behind the suggestion. */
import {
  type Area,
  errorText,
  type PageBox,
  type Rule,
  useAddressArea,
  usePeople,
  useSaveRule,
  useSetAddressArea,
} from "../../api/client";
import { visible } from "../../text";
import { rewriteNote } from "../rules/RuleSheet";
import { undoAction, useToast } from "../Toasts";
import { ruleIn } from "./ruleIn";

const SAYS = {
  document: "This document has its own address area.",
  none: "This document has no address area: nobody is looked for on it.",
} as const;

export function DocumentAddressArea({
  driveId,
  open,
  shown,
  read,
  rule,
}: {
  driveId: string;
  open: boolean;
  /** The address area drawn on the page: the address dam found, or a rule's own area. */
  shown: Area | null;
  /** Page 1 was read, so an address that was not found is not there. */
  read: boolean;
  /** The rule behind the current suggestion. */
  rule: Rule | null;
}) {
  const people = usePeople();
  const area = useAddressArea(driveId);
  const set = useSetAddressArea();
  const saveRule = useSaveRule();
  const toast = useToast();
  // without people there is nobody to look for, so the area does not matter
  if (!people.data?.people.length || !area.data) return null;
  const { state, box } = area.data;
  if (!open && state !== "none") return null;
  if (state === "general" && !shown && !read) return null;
  const busy = set.isPending || saveRule.isPending;

  // the rule gets the area, and the document follows the rule again
  const giveToRule = async (to: Rule, place: PageBox) => {
    try {
      await saveRule.mutateAsync({ rule: ruleIn(to, { person_zone: place }), replaces: to.id });
      await set.mutateAsync({ driveId, box: "general" });
    } catch {
      return; // said below the buttons
    }
    toast({
      kind: "info",
      text: `Address area saved for all letters of rule ${to.id}.`,
      action: undoAction(() => {
        saveRule.mutate({ rule: ruleIn(to), replaces: to.id });
        set.mutate({ driveId, box: place });
      }),
    });
  };

  const says =
    state !== "general"
      ? SAYS[state]
      : shown
        ? shown.rule_id
          ? `This document uses the address area of rule ${visible(shown.rule_id)}.`
          : "The box shows where dam found the address."
        : "No address with a name from your People list was found on page 1.";
  const failed = set.error ?? saveRule.error;
  return (
    <div className="document-address-area" role="group" aria-label="Address area of this document">
      <span className="hint">{says}</span>
      {state === "document" && box && rule && (
        <button
          type="button"
          disabled={busy}
          title={rule.learned ? undefined : visible(rewriteNote("Saving", rule.file))}
          onClick={() => void giveToRule(rule, box as PageBox)}
        >
          Use it for all letters of rule {visible(rule.id)}
        </button>
      )}
      {state === "document" && !rule && (
        <span className="hint">To use it on similar documents, make a rule for them first.</span>
      )}
      {state === "general" ? (
        shown && (
          <button type="button" disabled={busy} onClick={() => set.mutate({ driveId, box: null })}>
            No address area on this document
          </button>
        )
      ) : (
        <button type="button" disabled={busy} onClick={() => set.mutate({ driveId, box: "general" })}>
          Let dam find the address
        </button>
      )}
      {failed && (
        <p className="error" role="alert">
          {visible(errorText(failed))}
        </p>
      )}
    </div>
  );
}
