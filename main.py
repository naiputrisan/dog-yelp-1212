"""Your Dog's One-Line Yelp Review of Living With You — make.fun entry.

Writes one line (1-199 chars) to /output/entry.txt, per the kit gate:
UTF-8 text, not only white space. Falls back to ./entry.txt locally
when /output is not writable (e.g. running on a laptop).
"""

import os

# Revised for punch: tighter ambience beat, and the cheese drop becomes a
# nightly ritual the dog sees through — complaint up front, loyalty at the end.
LINE = (
    "★★★★☆ Ambience: baby voice, but only once guests leave. "
    "Service: 'walk in five minutes' means forty. Yet the chef drops "
    "cheese 'by accident' every single night — regular for life."
)


def main() -> None:
    assert 1 <= len(LINE) <= 199, len(LINE)
    assert "\n" not in LINE and LINE.strip(), "must be one non-empty line"
    out_dir = "/output" if os.access("/output", os.W_OK) else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)
    print(f"({len(LINE)} chars -> {path})")


if __name__ == "__main__":
    main()
