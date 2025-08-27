
def computegrade():
    score = input("Enter Score: ")

    try:
        scr = float(score)
        if scr >= 0.9:
            print("A")
        elif scr >= 0.8:
            print("B")
        elif scr >= 0.7:
            print("C")
        elif scr >= 0.6:
            print("D")
        elif scr < 0.6:
            print("F")
    except:
        print("Please enter a number between 0.0 and 1.0")