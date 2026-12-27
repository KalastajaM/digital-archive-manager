"""Who a document is for: the people in the address on page 1.

The address is found by its text first (``find_address``): lines one under the other that
end in a postcode and town and name someone from the people list, near the usual address
area or else anywhere in the top half of the page. Without one, a name in the usual area
is enough. A page with neither has no address. A box the owner drew (for the document or
in a rule) is used as drawn instead.

A person is found when one of their ``match`` strings is in a line of the area, or in two
lines of it one under the other. Text is folded like rule words (case and diacritics), and
a string of eight or more letters may differ by one character, since OCR misreads one now
and then. The result is never stored: it is computed from the page-1 layout when needed,
so a change to the people list or the zone applies at once.
"""

import re
from collections.abc import Sequence
from dataclasses import dataclass
from functools import cache

from dam import countries
from dam.address_areas import DocumentZone
from dam.config import Person
from dam.core.text import fold
from dam.extract.layout import Box, Line, Page1Layout, grown, lines_in_zone, union

# The address area is an approximation of the standard (see config.DEFAULT_ADDRESS_ZONE),
# so people detection keeps its own, wider tolerance of 3 % of the page on every side.
PEOPLE_MARGIN = 0.03

FUZZY_MIN_LETTERS = 8  # a match string this long may differ by one character
_SPACES = re.compile(r"\s+")

BLOCK_LINES = 7  # the most lines an address has
BLOCK_INDENT = 0.02  # its lines start at the same place, give or take 4 mm of A4
BLOCK_GAP = 1.2  # the most space between two of its lines, in line heights
BLOCK_PADDING = (0.01, 0.006)  # around the text, for the box that is drawn
TOP_HALF = 0.5  # an address outside the usual area starts above this
# what may stand before a name in an address (folded, without the final dot)
_TITLES = (
    "mr|mrs|ms|miss|dr|dhr|de heer|heer|mevr|mevrouw|mw|fam|familie|"
    "hr|herr|frau|herra|rouva|neiti|t\\.?a\\.?v|attn|c/o"
)


@dataclass
class PeopleContext:
    """What person detection needs: the list, the archive-wide address zone, the person
    the owner assigned to this document (None: none), and the document's own address area
    (``dam.address_areas``: a box, ``"none"``, or None when the general one applies)."""

    people: Sequence[Person]
    address_zone: Box
    assigned: str | None = None
    document_zone: DocumentZone | None = None


def _norm(text: str) -> str:
    return _SPACES.sub(" ", fold(text)).strip()


def _within_one_edit(pattern: str, text: str) -> bool:
    """``pattern`` occurs in ``text`` with at most one inserted, deleted or changed
    character (approximate substring search; the strings are a few dozen characters)."""
    m = len(pattern)
    if m == 0:
        return True
    previous = list(range(m + 1))  # edit distance of each pattern prefix, empty text
    if previous[m] <= 1:
        return True
    for ch in text:
        current = [0]  # a match may start anywhere
        for i in range(1, m + 1):
            cost = 0 if pattern[i - 1] == ch else 1
            current.append(min(previous[i - 1] + cost, previous[i] + 1, current[i - 1] + 1))
        if current[m] <= 1:
            return True
        previous = current
    return False


def _found(pattern: str, candidates: Sequence[str]) -> bool:
    letters = sum(c.isalpha() for c in pattern)
    if any(pattern in c for c in candidates):
        return True
    return letters >= FUZZY_MIN_LETTERS and any(_within_one_edit(pattern, c) for c in candidates)


def _boxed_candidates(lines: list[Line]) -> list[tuple[str, Box]]:
    """Each line, and each two lines one under the other joined with a space, with the box
    that holds the text."""
    ordered = sorted(lines, key=lambda ln: (ln.box[1], ln.box[0]))
    texts = [_norm(ln.text) for ln in ordered]
    out = [(t, ln.box) for t, ln in zip(texts, ordered, strict=True) if t]
    for upper, lower, a, b in zip(ordered, ordered[1:], texts, texts[1:], strict=False):
        height = max(upper.box[3] - upper.box[1], lower.box[3] - lower.box[1])
        gap = lower.box[1] - upper.box[3]
        if a and b and gap <= 1.5 * height:
            box = (
                min(upper.box[0], lower.box[0]),
                min(upper.box[1], lower.box[1]),
                max(upper.box[2], lower.box[2]),
                max(upper.box[3], lower.box[3]),
            )
            out.append((f"{a} {b}", box))
    return out


def _candidates(lines: list[Line]) -> list[str]:
    return [text for text, _ in _boxed_candidates(lines)]


def detect_people(
    layout: Page1Layout | None, zone: Sequence[float], people: Sequence[Person]
) -> list[str]:
    """The names (as in the people list, in its order) of the people found in ``zone`` of
    page 1; ``[]`` for a page that is not read or has none."""
    if layout is None or not people:
        return []
    return _people_in(lines_in_zone(layout.lines, zone, PEOPLE_MARGIN), people)


def _people_in(lines: list[Line], people: Sequence[Person]) -> list[str]:
    candidates = _candidates(lines)
    if not candidates:
        return []
    found = []
    for person in people:
        patterns = [p for p in (_norm(m) for m in person.match) if p]
        if any(_found(p, candidates) for p in patterns):
            found.append(person.name)
    return found


def pick_person(found: list[str]) -> str | None:
    """Exactly one person found is the person; none or several: nobody."""
    return found[0] if len(found) == 1 else None


def person_line(
    layout: Page1Layout | None, zone: Sequence[float], people: Sequence[Person], name: str
) -> Box | None:
    """Where in ``zone`` the person ``name`` was found: the box of the line (or of the two
    lines) that hold one of their ``match`` strings; None when not found."""
    if layout is None:
        return None
    person = next((p for p in people if p.name == name), None)
    if person is None:
        return None
    patterns = [p for p in (_norm(m) for m in person.match) if p]
    for text, box in _boxed_candidates(lines_in_zone(layout.lines, zone, PEOPLE_MARGIN)):
        if any(_found(p, [text]) for p in patterns):
            return box
    return None


# -- finding the address by its text ---------------------------------------------------


@dataclass(frozen=True)
class Address:
    """The address on page 1: its ``box``, the ``people`` found in it (in the order of the
    people list) and the box of the ``line`` that names the first of them."""

    box: Box
    people: list[str]
    line: Box


@cache
def _short_forms(match: str) -> re.Pattern[str] | None:
    """How an address may shorten the normalized name ``match``: "M. Visser", "M.J. Visser"
    or "Visser Michiel" for "michiel visser", at the start of a line or after a title. None
    for a name of one word, or one that is already an initial and a surname."""
    first, _, rest = match.partition(" ")
    if not rest or len(first.rstrip(".")) < 2:
        return None
    initials = rf"{re.escape(first[0])}\.?\s?(?:[a-z]\.\s?){{0,3}}"
    turned = rf"{re.escape(rest)},? {re.escape(first)}"
    return re.compile(
        rf"(?:(?:{_TITLES})\.?:?\s+)*(?:{initials}{re.escape(rest)}|{turned})(?![^\W_])"
    )


def _shortened(lines: Sequence[Line], people: Sequence[Person]) -> list[tuple[str, Box]]:
    """The people whose shortened name starts one of ``lines``, with that line's box."""
    out = []
    for person in people:
        forms = [f for f in (_short_forms(_norm(m)) for m in person.match) if f]
        for ln in lines:
            if any(f.match(_norm(ln.text)) for f in forms):
                out.append((person.name, ln.box))
                break
    return out


def shortened_people(
    layout: Page1Layout | None, zone: Sequence[float], people: Sequence[Person]
) -> list[tuple[str, Box]]:
    """The people whose shortened name ("M. Visser") starts a line of ``zone``, with that
    line's box. Only for an area the owner drew: there the text is known to be an address."""
    if layout is None:
        return []
    return _shortened(lines_in_zone(layout.lines, zone, PEOPLE_MARGIN), people)


def _is_postal(text: str) -> bool:
    # every pack, not only the countries that are on: a letter from abroad has an address
    # too, and it only counts with a name from the people list above it
    patterns = (p.postal_line for p in countries.ALL)
    return any(p.search(text.strip()) for p in patterns if p is not None)


def _next_line(lines: Sequence[Line], line: Line, down: bool) -> Line | None:
    """The line right above or below ``line`` in the same block: it starts at the same
    place and is close. Text beside the block is passed over."""
    height = line.box[3] - line.box[1]
    best: tuple[float, Line] | None = None
    for other in lines:
        if other is line or abs(other.box[0] - line.box[0]) > BLOCK_INDENT:
            continue
        gap = other.box[1] - line.box[3] if down else line.box[1] - other.box[3]
        tall = max(height, other.box[3] - other.box[1])
        # the boxes of two lines may overlap a little, as OCR draws them
        if -0.5 * tall <= gap <= BLOCK_GAP * tall and (best is None or gap < best[0]):
            best = (gap, other)
    return best[1] if best else None


def _block(lines: Sequence[Line], start: Line, down: bool) -> list[Line]:
    """``start`` and the lines above it (``down``: below it), nearest first."""
    block = [start]
    while len(block) < BLOCK_LINES:
        found = _next_line(lines, block[-1], down)
        if found is None or found in block:
            break
        block.append(found)
    return block


def _is_name_like(text: str) -> bool:
    """Not a barcode or a mailing number, which some senders print above the address."""
    letters = sum(c.isalpha() for c in text)
    return letters >= 2 and letters > sum(c.isdigit() for c in text)


def _address(block: list[Line], people: Sequence[Person], shortened: bool) -> Address | None:
    """``block`` (from the top) as an address, or None when it names nobody."""
    while block and not _is_name_like(block[0].text):
        block = block[1:]
    names = _people_in(block, people)
    if names:
        patterns = [_norm(m) for p in people if p.name == names[0] for m in p.match]
        line = next(
            box
            for text, box in _boxed_candidates(block)
            if any(p and _found(p, [text]) for p in patterns)
        )
    else:
        short = _shortened(block, people) if shortened else []
        if not short:
            return None
        names, line = [name for name, _ in short], short[0][1]
    return Address(grown(union([ln.box for ln in block]), BLOCK_PADDING), names, line)


def _overlap(a: Box, b: Box) -> float:
    across = min(a[2], b[2]) - max(a[0], b[0])
    down = min(a[3], b[3]) - max(a[1], b[1])
    return across * down if across > 0 and down > 0 else 0.0


def find_address(
    layout: Page1Layout | None, usual: Sequence[float], people: Sequence[Person]
) -> Address | None:
    """The address of page 1 that names someone from ``people``, or None. In this order: a
    postal address in or partly in the ``usual`` area, a name in that area without a
    postcode under it, a postal address elsewhere in the top half of the page."""
    if layout is None or not people:
        return None
    lines = layout.lines
    postal = []
    for ln in lines:
        if _is_postal(ln.text):
            found = _address(_block(lines, ln, down=False)[::-1], people, shortened=True)
            if found is not None:
                postal.append(found)
    area = grown(usual, PEOPLE_MARGIN)
    near = [a for a in postal if _overlap(a.box, area) > 0]
    if near:
        return max(near, key=lambda a: _overlap(a.box, area))
    names = detect_people(layout, usual, people)
    if names:
        line = person_line(layout, usual, people, names[0])
        inside = lines_in_zone(lines, usual, PEOPLE_MARGIN)
        # the box shows the text around the name, not the whole area it was looked for in
        seed = next((ln for ln in inside if _overlap(ln.box, line) > 0), None)
        block = (
            [seed, *_block(inside, seed, down=False)[1:], *_block(inside, seed, down=True)[1:]]
            if seed is not None
            else []
        )
        return Address(grown(union([line, *(ln.box for ln in block)]), BLOCK_PADDING), names, line)
    top = [a for a in postal if a.box[1] < TOP_HALF]
    return min(top, key=lambda a: a.box[1], default=None)
