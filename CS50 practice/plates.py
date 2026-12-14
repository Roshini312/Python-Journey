def main():
    plate = input("Plate: ")
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")


def is_valid(s):


    if len(s) < 2 or len(s) > 6:
        return False

    if not s[:2].isalpha():
        return False

    if not s.isalnum():
        return False

    number_started = False

    for i in s:
        if i.isdigit():
            if not number_started:
                number_started = True
                if i == "0":
                    return False
        elif number_started:
            return False

    return True


main()
