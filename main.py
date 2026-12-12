import os

# Revised: sharper cascade (rent -> Steam sale -> DoorDash sushi for one)
# and a wallet-specific closing image instead of a generic broke joke.
LINE = (
    "Yesterday I was $2,847 of pure confidence; today rent took $1,450, "
    "Steam's '90% off' took $212, DoorDash sushi for one took $58 — "
    "now I'm just a leather envelope for a $6.40 CVS receipt."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
