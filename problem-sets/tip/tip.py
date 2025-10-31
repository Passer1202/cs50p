def main():
    dollars = dollars_to_float(input("How much was the meal? "))
    percent = percent_to_float(input("What percentage would you like to tip? "))
    tip = dollars * percent
    print(f"Leave ${tip:.2f}")


def dollars_to_float(d):
    # $100.0 -> 100.0
    return float(d.strip().strip("$"))


def percent_to_float(p):
    # 15% -> 0.15
    return float(p.strip().strip("%")) / 100


main()