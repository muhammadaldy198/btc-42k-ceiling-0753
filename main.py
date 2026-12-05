import os

CALL = (
    "BTC falls to $41,800 within 72 hours: $46,000 flipped into "
    "trapped-buyer resistance, and the 13% flush cleared leverage, "
    "not spot supply."
)


def main():
    assert 1 <= len(CALL) <= 160
    assert CALL.isascii()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(CALL)


if __name__ == "__main__":
    main()
