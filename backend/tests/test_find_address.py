"""Finding the address on page 1 by its text: a name from the people list above a postcode
and town, in the usual area or elsewhere in the top half."""

import pytest

from dam import countries
from dam.config import Person
from dam.extract.layout import Line, Page1Layout
from dam.rules.engine import DOCUMENT_AREA, person_for
from dam.rules.people import PeopleContext, find_address

USUAL = countries.get("fi").address_zone
JAN = Person(name="Jan", match=["Jan de Vries"])
TIINA = Person(name="Tiina", match=["Tiina Virtanen"])
PEOPLE = [JAN, TIINA]


def page(*lines, x=0.075, y=0.2, pitch=0.018):
    """Lines one under the other; a tuple gives a line its own place."""
    out = []
    for i, ln in enumerate(lines):
        text, (lx, ly) = ln if isinstance(ln, tuple) else (ln, (x, y + i * pitch))
        out.append(Line(text, (lx, ly, lx + 0.12, ly + 0.013)))
    return Page1Layout(out, "vision")


def names(layout, usual=USUAL):
    found = find_address(layout, usual, PEOPLE)
    return found.people if found else None


def test_a_card_statement_left_of_the_usual_area():
    letter = page(
        "( ABCDE26121101XYZ0002 / 00000032 )",
        "Voorbeeld B.V.",
        "Mr J. de Vries",
        "Dorpsstraat 18",
        "1234 AB UTRECHT",
    )
    found = find_address(letter, USUAL, PEOPLE)
    assert found.people == ["Jan"] and found.line == letter.lines[2].box
    # around the four lines of the address, without the mailing number above it
    assert found.box == pytest.approx((0.065, 0.212, 0.205, 0.291))


def test_an_address_far_from_the_usual_area_is_found_in_the_top_half_only():
    lines = ("Tiina Virtanen", "Kotikatu 1", "00100 HELSINKI")
    assert names(page(*lines, x=0.6, y=0.1)) == ["Tiina"]
    assert names(page(*lines, x=0.1, y=0.7)) is None


def test_a_name_without_a_postcode_counts_only_in_the_usual_area():
    assert names(page("Tiina Virtanen")) == ["Tiina"]
    assert names(page("Tiina Virtanen", x=0.6, y=0.1)) is None


def test_a_receipt_has_no_address():
    receipt = page("K-Market", "Mannerheimintie 1", "00100 HELSINKI", "Maito 1,29", "Yhteensä 1,29")
    assert names(receipt) is None
    assert find_address(None, USUAL, PEOPLE) is None
    assert find_address(page("Tiina Virtanen"), USUAL, []) is None


def test_the_address_near_the_usual_area_wins_over_another_one():
    other = [
        ("Jan de Vries", (0.6, 0.05)),
        ("Dorpsstraat 18", (0.6, 0.068)),
        ("1234 AB Utrecht", (0.6, 0.086)),
    ]
    assert names(page("Tiina Virtanen", "Kotikatu 1", "00100 Helsinki", *other)) == ["Tiina"]


def test_text_beside_or_away_from_the_address_is_not_part_of_it():
    beside = ("Jan de Vries", (0.6, 0.2))
    assert names(page("Tiina Virtanen", "Kotikatu 1", "00100 Helsinki", beside)) == ["Tiina"]
    # too far above the postcode, and outside the usual area
    apart = page(("Tiina Virtanen", (0.6, 0.05)), ("00100 Helsinki", (0.6, 0.2)))
    assert names(apart) is None


@pytest.mark.parametrize(
    "line",
    ["J. de Vries", "J.P. de Vries", "Dhr. J de Vries", "De heer J. de Vries", "de Vries, Jan"],
)
def test_a_shortened_name_in_a_postal_address(line):
    assert names(page(line, "Dorpsstraat 18", "1234 AB Utrecht")) == ["Jan"]


@pytest.mark.parametrize(
    "line", ["A.J. de Vries", "Anna J. de Vries", "P. de Vries", "J. de Vriesman", "Fam. de Vries"]
)
def test_someone_else_is_not_the_shortened_name(line):
    assert names(page(line, "Dorpsstraat 18", "1234 AB Utrecht")) is None


def test_a_shortened_name_needs_a_postal_address():
    assert names(page("J. de Vries")) is None


def test_a_shortened_name_counts_in_an_area_the_owner_drew():
    letter = page("J. de Vries", x=0.6, y=0.7)
    who = person_for(PeopleContext(PEOPLE, USUAL, None, (0.58, 0.68, 0.8, 0.75)), letter)
    assert (who.name, who.source, who.line) == ("Jan", DOCUMENT_AREA, letter.lines[0].box)
    assert person_for(PeopleContext(PEOPLE, USUAL), letter).name is None


def test_two_people_with_the_same_initial_are_both_found():
    twins = [JAN, Person(name="Joke", match=["Joke de Vries"])]
    letter = page("J. de Vries", "Dorpsstraat 18", "1234 AB Utrecht")
    assert find_address(letter, USUAL, twins).people == ["Jan", "Joke"]


@pytest.mark.parametrize(
    ("code", "text", "is_one"),
    [
        ("nl", "1234 AB UTRECHT", True),
        ("nl", "NL-1234AB Utrecht", True),
        ("nl", "Dorpsstraat 18, 1234 AB Utrecht", True),
        ("nl", "2026 is het jaar", False),
        ("nl", "Kenmerk 1234 AB 5678", False),
        ("fi", "00100 HELSINKI", True),
        ("fi", "FI-00100 Helsinki", True),
        ("fi", "Kotikatu 1, 00100 Helsinki", True),
        ("fi", "Laskun numero 12345", False),
        ("fi", "12345678 abc", False),
    ],
)
def test_the_postal_line_of_a_country(code, text, is_one):
    assert (countries.get(code).postal_line.search(text) is not None) is is_one
