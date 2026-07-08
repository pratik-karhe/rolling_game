
def check_year(n):
    if (n % 4 == 0 and n % 100 != 0) or (n % 400 == 0):
        return "year is leap year"
    else:
        return "year is not leap year"


def main(year = int(input("inter a year:"))):
    print(check_year(year))

main()