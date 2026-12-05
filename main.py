"""One Line to Your Past Self Before That Trade.

Writes exactly one line to /output/entry.txt: the warning sent back to
the moment just before the trade that should never have happened.
"""

from pathlib import Path

# Final warning: future self proves it with the rug minute, names the
# exact lies on the buy screen, and stops the click itself.
LINE = (
    "Don't click Swap, it's you from 18 minutes later: that 'LP burnt, "
    "dev doxxed' coin you ape your last $800 into at 1:13 a.m. rugs at "
    "1:31, and you'll still be awake at dawn calling its dead chart "
    "'just a dip'."
)


def main() -> None:
    assert 1 <= len(LINE) <= 280, "line must be 1-280 characters"
    assert LINE.strip(), "line must not be only whitespace"
    assert "\n" not in LINE and "\r" not in LINE, "line must be one line"
    assert LINE == LINE.strip(), "no leading or trailing whitespace"

    out = Path("/output/entry.txt")
    try:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(LINE, encoding="utf-8")
    except OSError:
        out = Path("entry.txt")
        out.write_text(LINE, encoding="utf-8")

    written = out.read_text(encoding="utf-8")
    assert written == LINE, f"readback mismatch: {written!r} != {LINE!r}"

    print(f"{LINE} ({len(LINE)} chars) -> {out}")


if __name__ == "__main__":
    main()
