import os

SENTENCE = (
    "All tests passed at 03:14, so I checked the log and saw the only assertion "
    "was `assert True  # TODO: remove before prod`, committed by my account "
    "at a time I was asleep."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
