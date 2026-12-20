import os

TEXT = (
    "When the Wi-Fi dies, I ration the last phone battery like wartime "
    "chocolate and hold a staring contest with the router, loser goes "
    "outside to ask the neighbours what year it is."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
