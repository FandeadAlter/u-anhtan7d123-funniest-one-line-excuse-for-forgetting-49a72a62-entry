"""Raccoon Read Receipt.

A tiny program that assembles one excuse for a forgotten reply from its
named parts, checks the result, and writes it for judging.
"""

from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class Scene:
    """The concrete details that make the excuse specific."""

    time: str
    place: str
    animal: str
    stolen: str
    message: str


@dataclass(frozen=True)
class Excuse:
    """The beats of the excuse, in the order they are told."""

    scene: Scene
    apology: str
    theft_verb: str
    reading_verb: str
    assumption: str

    def assemble(self) -> str:
        scene = self.scene
        culprit = f"a {scene.place} {scene.animal}"
        return (
            f"{self.apology}: at {scene.time}, {culprit} "
            f"{self.theft_verb} my {scene.stolen}, "
            f"{self.reading_verb} your {scene.message}, "
            f"and {self.assumption}."
        )


def build_excuse() -> Excuse:
    return Excuse(
        scene=Scene(
            time="11:42 p.m.",
            place="laundromat",
            animal="raccoon",
            stolen="phone",
            message="text",
        ),
        apology="Sorry I forgot to reply",
        theft_verb="stole",
        reading_verb="read",
        assumption="I assumed it would answer",
    )


def self_check(line: str, scene: Scene) -> None:
    assert line, "excuse must not be empty"
    assert "\n" not in line and "\r" not in line, "excuse must be one line"
    assert len(line) <= 200, f"excuse is {len(line)} characters, over 200"
    assert scene.time in line, "the exact time must appear"
    assert scene.animal in line, "the animal must appear"
    assert line.endswith("."), "excuse should be a complete sentence"


def write_entry(line: str) -> Path:
    output = Path("/output/entry.txt")
    try:
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(line, encoding="utf-8")
    except OSError:
        output = Path("entry.txt")
        output.write_text(line, encoding="utf-8")
    return output


def main() -> None:
    excuse = build_excuse()
    line = excuse.assemble()
    self_check(line, excuse.scene)
    write_entry(line)
    print(line)


if __name__ == "__main__":
    main()
