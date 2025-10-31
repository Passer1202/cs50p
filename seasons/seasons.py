from datetime import date
import re,sys,inflect

debug = 0

def main():
    
    minutes = get_timedelta_in_minutes()

    if minutes == 0:
        return "Zero minutes"
    
    return f"{convert_int_to_english_by_inflect(minutes)} minutes".capitalize()


def get_timedelta_in_minutes():

    if date_of_birth := input("Date of Birth (YYYY-MM-DD): "):
        if re.search(r"^\d{4}-\d{2}-\d{2}$", date_of_birth):
            year, month, day = map(int, date_of_birth.split("-"))
            if debug == 1:
                return (date(2000,1,1)-date(year, month, day)).days*24*60
            else:
                return (date.today()-date(year, month, day)).days*24*60
            
    sys.exit("Invalid date format. Please use YYYY-MM-DD.")       



def convert_int_to_english_by_inflect(minutes):
    p = inflect.engine()
    return p.number_to_words(minutes,andword="")  # Remove "and" for consistency


def convert_int_to_english(minutes):

    """
    the ugly handmade implementation
    """
        
    if minutes >= 10000000000:
        first_part = minutes // 1000000000
        last_part = minutes - first_part*1000000000
        if last_part == 0:
            return convert_int_to_english(first_part) + " billion"
        if last_part < 100:
            return convert_int_to_english(first_part) + " billion " + convert_int_to_english(last_part)
        return convert_int_to_english(first_part) + " billion, " + convert_int_to_english(last_part)
    elif minutes >= 1000000:
        first_part = minutes // 1000000
        last_part = minutes - first_part*1000000
        if last_part == 0:
            return convert_int_to_english(first_part) + " million"
        if last_part < 100:
            return convert_int_to_english(first_part) + " million " + convert_int_to_english(last_part)
        return convert_int_to_english(first_part) + " million, " + convert_int_to_english(last_part)
    elif minutes >= 1000:
        first_part = minutes // 1000
        last_part = minutes - first_part*1000
        if last_part == 0:
            return convert_int_to_english(first_part) + " thousand"
        if last_part < 100:
            return convert_int_to_english(first_part) + " thousand " + convert_int_to_english(last_part)
        return convert_int_to_english(first_part) + " thousand, " + convert_int_to_english(last_part)
    elif minutes >= 100:
        first_part = minutes // 100
        last_part = minutes - first_part*100
        if last_part == 0:
            return convert_int_to_english(first_part) + " hundred"
        return convert_int_to_english(first_part) + " hundred " + convert_int_to_english(last_part)
    elif minutes >= 20:
        tens = ["", "", "twenty", "thirty", "forty", "fifty", "sixty", "seventy", "eighty", "ninety"]
        first_part = minutes // 10
        last_part = minutes - first_part * 10
        if last_part == 0:
            return tens[first_part]
        return tens[first_part] + "-" + convert_int_to_english(last_part)
    elif minutes >= 10:
        teens = ["ten", "eleven", "twelve", "thirteen", "fourteen", "fifteen", "sixteen", "seventeen", "eighteen", "nineteen"]
        return teens[minutes - 10]
    elif minutes >= 1:
        ones = ["", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine"]
        return ones[minutes]

if __name__ == "__main__":
    print(main())
