try:
    name = input("Enter your name:")
    print("Information for marks (must be between 0 to 100)")
    science = int(input("Enter the marks of science:"))
    maths = int(input("Enter the marks of maths:"))
    english = int(input("Enter the marks of english:"))
    if 0 <= science <= 100 and 0 <= maths <= 100 and 0 <= english <= 100:

        marks = science + maths + english
        average = marks / 3

        print("Your name is:", name)
        print("Your total marks is:", marks)
        print("Your average is:", average)

        if science >= 40 and maths >= 40 and english >= 40:
            print("You have passed the examination.")

            if average >= 80:
                print("Your grade is A.")
            elif average >= 60:
                print("Your grade is B.")
            else:
                print("Your grade is C.")

        else:
            print("You have failed the examination.")
            if science < 40:
                print("You have failed in science.")
            if maths < 40:
                print("You have failed in maths.")
            if english < 40:
                print("You have failed in english.")

    else:
        print("Invalid marks.")

except ValueError:
    print("Please enter a valid numeric marks.")
