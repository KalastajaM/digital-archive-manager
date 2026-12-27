import type { Rule, RuleIn } from "../../api/client";

/** A stored rule as the save call takes it, with changes. */
export const ruleIn = (r: Rule, over: Partial<RuleIn> = {}): RuleIn => ({
  id: r.id,
  when: {
    text_contains: r.when.text_contains,
    filename_matches: r.when.filename_matches,
    folder_is: r.when.folder_is,
    zones: r.when.zones,
    person: r.when.person,
  },
  then: r.then,
  person_zone: r.person_zone,
  sender: r.sender,
  ...over,
});
