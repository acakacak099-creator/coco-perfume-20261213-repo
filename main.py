"""Coco Mademoiselle inspired-by home perfume recipe entry."""
import os

ENTRY = (
    "Mademoiselle, Weekend Edition (10 ml spray). You need a 10 ml spray "
    "bottle, funnel, perfumer's alcohol (or vodka), and essential/"
    "fragrance oils. Build it backwards, base first, so the "
    "citrus stays bright: 1) Into the bottle: 6 drops patchouli, 4 vetiver, "
    "5 vanilla, 6 white musk — the warm, powdery base. 2) Heart: 8 drops "
    "rose, 6 jasmine, 4 lychee fragrance oil for that juicy lift. 3) Top, "
    "last: 10 drops sweet orange and 8 bergamot. 4) Fill to the neck with "
    "alcohol (about 8 ml), cap, and shake 30 seconds. Rest it in a dark "
    "cupboard 48 hours, shaking daily — no long maceration. Spray, wait a "
    "minute: sparkling orange-bergamot, then rose-jasmine-lychee, settling "
    "into patchouli, vetiver, vanilla, clean musk. Too sharp? Add 2 drops "
    "vanilla. Patch-test first."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
