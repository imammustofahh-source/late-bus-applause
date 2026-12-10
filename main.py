"""Write the late excuse (200-char cap) to entry.txt.

Craft note: the bus finally being on time is the disaster, and the
applause explains the lateness better than any traffic claim.
"""
import os
from pathlib import Path

ENTRY = "I'm late because the 8:04 bus arrived at 8:04 for the first time in 6 years, and I stood there applauding it instead of getting on, like a man watching weather he'd only heard described."
assert len(ENTRY) <= 200

out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(ENTRY, encoding="utf-8")
# Revision: 'weather he'd only heard described' kept as the closing image.
