def convert(emoticon):
    # emoticon to emoji conversion
    # :) to 😊
    # :( to ☹️
    return emoticon.replace(":)", "😊").replace(":(", "☹️")

def main():
    emoticon = input()
    print(convert(emoticon))

if __name__ == "__main__":
    main()