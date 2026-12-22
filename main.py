"""Delegated to a Raccoon.

Assembles one excuse for a forgotten reply beat by beat — denial,
theft, verdict — validates the finished line, and writes it out.
"""

from dataclasses import dataclass
from pathlib import Path

MAX_CHARS = 200


@dataclass(frozen=True)
class Cast:
    """Who did what, where: the specifics that sell the excuse."""

    animal: str
    place: str
    stolen: str
    message: str


@dataclass(frozen=True)
class Script:
    """The fixed wording around the cast's cameo."""

    denial: str
    promise: str
    verdict: str


def denial_beat(script: Script) -> str:
    return script.denial


def theft_beat(cast: Cast, script: Script) -> str:
    return (
        f"The {cast.animal} who stole my {cast.stolen} at the "
        f"{cast.place} read your {cast.message} and said, "
        f"'{script.promise}'"
    )


def verdict_beat(script: Script) -> str:
    return script.verdict


def normalize_beat(beat: str) -> str:
    """Collapse all internal whitespace so a beat stays on one line."""
    return " ".join(beat.split())


def assemble(cast: Cast, script: Script) -> str:
    """Join the three beats in telling order with single spaces."""
    beats = (denial_beat(script), theft_beat(cast, script), verdict_beat(script))
    normalized = tuple(normalize_beat(beat) for beat in beats)
    if any(not beat for beat in normalized):
        raise ValueError("every beat of the excuse must contain text")
    return " ".join(normalized)


def validation_checks(line: str, cast: Cast) -> tuple[tuple[bool, str], ...]:
    """Each check as (passed, failure message), evaluated up front."""
    return (
        (bool(line), "excuse must not be empty"),
        ("\n" not in line and "\r" not in line, "excuse must be one line"),
        (len(line) <= MAX_CHARS, f"excuse is {len(line)} characters, over {MAX_CHARS}"),
        (cast.animal in line, "the animal must appear"),
        (line.count(cast.animal) == 1, "the animal should appear exactly once"),
        (cast.place in line, "the place must appear"),
        (cast.stolen in line, "the stolen item must appear"),
        (cast.message in line, "the ignored message must appear"),
        (line == line.strip(), "excuse must not have leading or trailing space"),
        ("\t" not in line, "excuse must not contain tabs"),
        (line.endswith("."), "excuse should end with a full stop"),
        ("  " not in line, "beats must be single-spaced"),
    )


def self_check(line: str, cast: Cast) -> None:
    for passed, message in validation_checks(line, cast):
        assert passed, message


def write_entry(line: str, destinations: tuple[Path, ...] = (Path("/output/entry.txt"), Path("entry.txt"))) -> Path:
    """Write to the first destination that accepts the entry."""
    last_error: OSError | None = None
    for output in destinations:
        try:
            output.parent.mkdir(parents=True, exist_ok=True)
            output.write_text(line, encoding="utf-8")
            return output
        except OSError as error:
            last_error = error
    raise last_error  # type: ignore[misc]


def build_line() -> tuple[str, Cast]:
    cast = Cast(animal="raccoon", place="laundromat", stolen="phone", message="text")
    script = Script(
        denial="I didn't ignore you; I delegated.",
        promise="I've got this.",
        verdict="Apparently, it did not.",
    )
    return assemble(cast, script), cast


def main() -> None:
    line, cast = build_line()
    self_check(line, cast)
    write_entry(line)
    print(line)


if __name__ == "__main__":
    main()
