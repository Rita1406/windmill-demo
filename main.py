from datetime import datetime

def main():
    now = datetime.now()

    text = f"Eseguito alle: {now}"

    print(text)

    with open("log.txt", "a") as f:
        f.write(text + "\n")

if __name__ == "__main__":
    main()