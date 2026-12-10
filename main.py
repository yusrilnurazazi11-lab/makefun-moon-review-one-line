import os

LINE = "Beautiful oceans, promising species, terrible tenants—four stars, would orbit again."


def main():
    for path in ("/output/entry.txt", "output/entry.txt"):
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8") as f:
                f.write(LINE + "\n")
            return
        except OSError:
            continue
    print(LINE)


if __name__ == "__main__":
    main()
