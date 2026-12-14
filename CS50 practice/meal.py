def main():
    ask=input("What time is it? ")
    t = convert(ask)
    if 8.0>=t>=7.0:
        print("Breakfast time")
    elif 13.0>=t>=12.0:
        print("Lunch time")
    elif 19.0>=t>=18.0:
        print("Dinner time")



def convert(time):
    hour,min = time.split(":")
    total=float(hour) + float(min)/60
    return total

if __name__ == "__main__":
    main()
