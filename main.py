#!/usr/bin/env python3
"""Your Mom's Most Repeated Line — make.fun entry.

Writes the single line Mom has repeated ten thousand times to
/output/entry.txt (one line, at most 200 characters).
"""

import os

ENTRY = "Halo, Nak, udah makan belum? Jangan telat makan, nanti sakit — ibu sudah bilang seribu kali!"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")
