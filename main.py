"""A wordless cat crime scene, handed over exactly as drawn.

The artwork is a silent little mystery in a single square frame.
A tuxedo cat sits beside an overturned flowerpot, chin lifted and
chest out, looking far too proud for an innocent bystander. Loose
soil spills across the floorboards around the fallen pot, and a
trail of muddy paw prints wanders away from the mess, stopping
right at the cat's own feet. No caption is needed and none appears;
the evidence and the expression tell the entire joke together.
This script ships that picture untouched, byte for byte, to the
output location the bounty asks for, so what arrives is the scene
exactly as it was composed, paw prints and all.
"""

import hashlib
from pathlib import Path

HERE = Path(__file__).resolve().parent
ARTWORK_PATH = HERE / "entry.png"
OUTPUT_PATH = Path("/output/entry.png")


def digest_of(data: bytes) -> str:
    """Give back the SHA-256 digest of a blob, for quick comparison."""
    return hashlib.sha256(data).hexdigest()


def scene_is_intact(path: Path = ARTWORK_PATH) -> bool:
    """Check the bundled artwork exists and is a non-empty PNG file."""
    if not path.exists():
        return False
    data = path.read_bytes()
    return len(data) > 0 and data[:8] == b"\x89PNG\r\n\x1a\n"


def deliver_scene(source: Path = ARTWORK_PATH, target: Path = OUTPUT_PATH) -> Path:
    """Copy the crime scene picture to the target without changing it."""
    payload = source.read_bytes()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(payload)
    return target


def evidence_summary() -> str:
    """Sum up the case in one line for the printed delivery report."""
    return "one toppled pot, scattered soil, muddy paw prints, one proud cat"


def copies_match(source: Path = ARTWORK_PATH, target: Path = OUTPUT_PATH) -> bool:
    """Confirm the delivered file and the original are the same bytes."""
    return digest_of(source.read_bytes()) == digest_of(target.read_bytes())


def main() -> None:
    if not scene_is_intact():
        raise SystemExit("bundled entry.png is missing or is not a PNG")
    written = deliver_scene()
    blob = written.read_bytes()
    print(f"delivered {written} ({len(blob)} bytes, sha256 {digest_of(blob)[:16]}...)")
    print(f"identical to the bundled scene: {copies_match()}")
    print(f"evidence on file: {evidence_summary()}")


if __name__ == "__main__":
    main()
