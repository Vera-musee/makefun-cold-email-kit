#!/usr/bin/env python3
"""cold-email-formula — multi-line entry."""
import os
from pathlib import Path
# Each bracket is a deliberate slot, so the formula stays reusable without sounding generic.
# The subject offers three angles, letting a sender match curiosity, pain, or outcome.
# A short ask plus a referral exit keeps pressure low and still gives the reader a next step.
LINE = """Subject: Quick question about [Company] / [Name], one idea for [Pain Point] / [Company] + [Your Solution]
Hi [First Name], saw [Company] recently [trigger event]. Teams like yours usually tell us [pain point] eats [X hours] a week.
We help [similar companies] fix that with [Your Solution], typically seeing [specific result] in [timeframe].
Worth a 10-minute look on [Tuesday/Wednesday]? If not, tell me who owns [area] and I will go bother them instead.
Follow-up: Floating this back up, [First Name]. Happy to send a 2-minute teardown of [Company]'s [area] instead of a call."""
# Gate: total length within the limit, no stray padding at either end.
assert 0 < len(LINE) <= 1000 and LINE == LINE.strip()
# Required sections: Subject line, CTA (the 10-minute ask), and Follow-up.
assert "Subject" in LINE and "Follow-up" in LINE
assert "Worth a 10-minute look" in LINE
out = Path(os.environ.get("OUTPUT_DIR") or os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
print(LINE)
