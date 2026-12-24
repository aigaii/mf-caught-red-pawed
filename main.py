"""Caught Red-Pawed: the guilty-dog Christmas picture entry.

How the picture was chosen
--------------------------
Three candidate pictures were generated for this contest and compared
side by side on four things: whether the joke lands at a glance, whether
the scene tells a complete little story, how readable the dog's guilty
expression is, and overall visual craft (composition, detail, finish).

The winner, shipped here as ``assets/entry.png``, is a warm, painterly
illustration of a golden retriever frozen mid-crime beside a wrecked
Christmas dinner table. It won on expression first: the eyes roll up and
sideways toward whoever just walked in, while gravy drips from its
muzzle and down its chest -- the face alone sells the guilt before you
even register the evidence. The story is all there in one frame, too:
one paw still planted on the table edge, a half-eaten turkey drumstick
clutched in the other, a tipped wine glass bleeding across the
tablecloth, an overflowing gravy boat, a spent cracker, and Brussels
sprouts scattered across the floorboards. Around the chaos the room
stays cosy and unmistakably Christmas -- a lit tree with presents, a
wreath in the snowy window, candlelight -- which makes the dog's
disaster funnier by contrast. It also had the cleanest craft of the
three: coherent anatomy, no text, no watermark, and detail that holds
up at full size.

What this program does
----------------------
It copies the bundled picture to ``/output/entry.png`` (the path can be
overridden with the ``ENTRY_OUTPUT`` environment variable for local
testing), after checking that the source really is a PNG and fits the
size limit, and it verifies the written bytes match the source exactly.
"""

import os
from pathlib import Path

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1024 * 1024  # 1 MiB


def main() -> None:
    here = Path(__file__).resolve().parent
    source = here / "assets" / "entry.png"
    data = source.read_bytes()

    assert data.startswith(PNG_MAGIC), "assets/entry.png is not a PNG file"
    # A real PNG carries its IHDR header chunk right after the magic bytes;
    # checking it too catches truncated or mislabelled files the magic alone
    # would wave through.
    assert data[12:16] == b"IHDR", "assets/entry.png has no IHDR header chunk"
    assert 0 < len(data) <= MAX_BYTES, (
        f"picture is {len(data)} bytes, outside the allowed 1..{MAX_BYTES} range"
    )

    output = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.png"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_bytes(data)

    written = output.read_bytes()
    assert written == data, "written output does not match the source picture"
    print(f"wrote {len(written)} bytes to {output}")


if __name__ == "__main__":
    main()
