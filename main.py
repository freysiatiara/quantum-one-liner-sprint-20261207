LINE = "The cat in the box has started a podcast. Episode one: 'Am I Dead? Am I Alive? Am I Both? Am I Your Problem?' \u2014 five stars, zero listeners, infinite downloads."

if __name__ == "__main__":
    print(LINE)
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
