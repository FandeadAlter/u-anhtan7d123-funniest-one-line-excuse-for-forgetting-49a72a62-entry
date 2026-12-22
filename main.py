"""Delegated to a Raccoon.

A tiny program that assembles one excuse for a forgotten reply from its
named parts, checks the result, and writes it for judging.
"""

from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class Scene:
    """The concrete details that make the excuse specific."""

    place: str
    animal: str
    stolen: str
    message: str


@dataclass(frozen=True)
class Excuse:
    """The beats of the excuse, in the order they are told."""

    scene: Scene
    denial: str
    promise: str
    verdict: str

    def assemble(self) -> str:
        scene = self.scene
        return (
            f"{self.denial} The {scene.animal} who stole my "
            f"{scene.stolen} at the {scene.place} read your "
            f"{scene.message} and said, '{self.promise}' {self.verdict}"
        )


def build_excuse() -> Excuse:
    return Excuse(
        scene=Scene(
            place="laundromat",
            animal="raccoon",
            stolen="phone",
            message="text",
        ),
        denial="I didn't ignore you; I delegated.",
        promise="I've got this.",
        verdict="Apparently, it did not.",
    )


def self_check(line: str, scene: Scene) -> None:
    assert line, "excuse must not be empty"
    assert "\n" not in line and "\r" not in line, "excuse must be one line"
    assert len(line) <= 200, f"excuse is {len(line)} characters, over 200"
    assert scene.animal in line, "the animal must appear"
    assert scene.place in line, "the place must appear"
    assert line.endswith("."), "excuse should end with a full stop"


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
