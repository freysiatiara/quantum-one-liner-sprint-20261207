LINE = "The cat in the box has started a podcast. Episode one: 'Am I Dead? Am I Alive? Am I Both? Am I Your Problem?' \u2014 five stars, zero listeners, infinite downloads."

# Validation guard: the entry must be exactly one line and at most 280 chars.
assert "\n" not in LINE and "\r" not in LINE, "entry must be a single line"
assert len(LINE) <= 280, "entry exceeds 280 characters"

if __name__ == "__main__":
    print(LINE)
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    # Read-back check: the written file must match LINE byte-for-byte.
    with open("/output/entry.txt", "rb") as f:
        assert f.read() == LINE.encode("utf-8"), "entry.txt does not match LINE"
