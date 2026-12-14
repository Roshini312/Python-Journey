def convert(t1):
        t1=t1.replace(":)","🙂")
        t1=t1.replace(":(","🙁")
        return t1

def main():
    text=input()
    print(convert(text))


main()

