"""The Funniest 2030 Prediction in One Line — make.fun entry.

Mechanism: continuity joke, not sci-fi. The humour comes from a specific,
mundane detail — the robot vacuum still losing to the same rug cord it first
met in 2024. Believable because ordinary life stays ordinary; the twist is
that six years of "progress" changed nothing for the vacuum. The dated
callback (2024 → 2030) is the punchline: the future arrived, the cord won.
"""

import os

LINE = "In 2030, the robot vacuum will still be stuck on the same rug cord it first met in 2024."

assert 1 <= len(LINE) <= 160, f"line must be 1-160 chars, got {len(LINE)}"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)

print(f"Wrote {len(LINE)}-char entry to /output/entry.txt")
