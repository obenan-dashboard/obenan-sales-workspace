"""Print the public hospitality instructions for a chat that cannot read code folders."""
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
# A closed list. Never walk the working directory or include customer input.
FILES = (
    "AGENTS.md",
    "knowledge/engagement/HOSPITALITY_PITCH.md",
    "examples/pottery-stay.json",
    "knowledge/product/LANGUAGE_AND_CLAIM_BOUNDARIES.md",
    "knowledge/product/VALUE_PROPOSITION.md",
    "knowledge/product/FEATURES_OVERVIEW.md",
    "knowledge/product/PUBLIC_PRODUCT_UPDATES.md",
    "knowledge/voice/HOUSE_VOICE.md",
    "knowledge/proof/PUBLIC_PROOF_REGISTER.md",
    "knowledge/proof/LE_PAIN_QUOTIDIEN.md",
    "reference/directories/DIRECTORY_ROSTER.md",
    "assets/product-film/README.md",
    "knowledge/engagement/HOSPITALITY_REVIEW.md",
)


def packet():
    sections = ["# Obenan Sales Workspace | New pitch | Hospitality\n"
                "Text-only edition. Follow HOSPITALITY_PITCH.md below, including its "
                "output contract. It replaces the generic deck for this task. "
                "The host handles rendering and independent review.\n"]
    for name in FILES:
        path = ROOT / name
        if path.resolve() != path or not path.is_file():
            raise ValueError(f"Missing or redirected file: {name}")
        sections.append(f"\n----- {name} -----\n\n" + path.read_text(encoding="utf-8"))
    return "".join(sections)


if __name__ == "__main__":
    sys.stdout.buffer.write(packet().encode("utf-8"))
