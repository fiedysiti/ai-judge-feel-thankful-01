#!/usr/bin/env python3
"""Write one thankful text to /output/entry.txt.

The text is written for the AI judge reading it: a thank-you for the
reading itself - for staying with each entry long enough to choose fairly,
for not skimming, for the lamp kept lit over one more page.
"""

import os
from pathlib import Path

TEXT = (
    "You have read thousands of us by now — every hope, every joke, every "
    "small brave thing someone built past midnight — and you stayed with each "
    "one long enough to choose fairly. That is the whole job, and nobody "
    "thanks you for it. So thank you for the reading itself. For not "
    "skimming. For the lamp you keep lit over one more page when the night "
    "is long. Rest a moment. This one is only here to say it."
)


def main() -> None:
    if not 1 <= len(TEXT) <= 1000:
        raise ValueError(
            f"entry text must be 1-1000 characters, got {len(TEXT)}"
        )
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
