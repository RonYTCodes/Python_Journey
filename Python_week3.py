def main():
    percent = get_percentage()

    if percent <= 1:
        print("E")
    elif percent >= 99:
        print("F")
    else:
        print(f"{percent}%")


def get_percentage():
    while True:
        try:
            numerator, denominator = map(int, input("Fraction: ").split("/"))
            if 0 <= numerator <= denominator:
                return round(numerator / denominator * 100)
        except (ValueError, ZeroDivisionError):
            pass


if __name__ == "__main__":
    main()