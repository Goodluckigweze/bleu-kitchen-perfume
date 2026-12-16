import os

TEXT = """100g Bleu, weighed not dropped
Whole grams only, 1g kitchen scale. Weigh into a clean glass bottle: perfumer's alcohol 80g, lemon oil 6g, grapefruit oil 5g, mint oil 2g, ginger oil 2g, cedarwood oil 2g, sandalwood oil 2g, incense oil 1g. Total 100g, 20% oils.
1. Add incense, sandalwood and cedarwood to the alcohol; swirl 30 seconds.
2. Add ginger, then lemon, grapefruit and mint; swirl again.
3. Cap, shake 10 seconds, rest dark away from heat 14 days, shaking once daily. Label with the date.
4. Chill 2 hours, filter into a spray bottle, rest 48 hours.
Patch test: one spray inside the elbow, wait 24 hours; stop if it itches or reddens. Bright citrus first, cool mint and ginger, then dry woods and incense."""
CAP = 800

assert TEXT.isascii(), "entry must be ASCII"
assert len(TEXT) <= CAP, f"entry is {len(TEXT)} chars, cap is {CAP}"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="ascii", newline="") as f:
    f.write(TEXT)

with open("/output/entry.txt", "r", encoding="ascii", newline="") as f:
    assert f.read() == TEXT, "round-trip mismatch"

print(TEXT)
print(f"{len(TEXT)} chars, {len(TEXT.encode('ascii'))} bytes, cap {CAP}")
