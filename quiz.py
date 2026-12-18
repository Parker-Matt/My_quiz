import random #Imports random module for maths quiz


def math_quiz():
    score = 0
    print("\nMath Quiz", "\nTime to test your addition skills!", "\n")

    for x in range(5):
        num1 = random.randint(1, 20) #Sets value of num1 to a random int between 1-20
        num2 = random.randint(1, 20)#Sets value of num2 to a random int between 1-20

        print("What is", num1, "+", num2) #Displays
        answer = input("Answer: ") #Sets answer as the users input

        while not answer.isdigit():#Checks if the answer given does not contain numerical from 0-9
            answer = input("Please enter a whole number: ")#Loops back to require correct input if the above statement is True

        if int(answer) == num1 + num2: #Compares the users input to the sum of the values
            print("Correct!")
            score = score + 1 #Increases the value of score by 1 for every correct answer
        else:
            print("Incorrect!")

    return score


def english_quiz():
    score = 0
    print("\nEnglish Quiz", "\nTime to test your spelling skills!", "\n")


    print("Which is the correct spelling?","\nA. Beautiful","\nB. Beautifull","\nC. Butiful")
    answer = input("Answer: ").upper()#Use of .uppper() for comparison against stored values and correct value
    while answer not in ["A", "B", "C"]:#Checks if input from user is correct
        answer = input("Enter A, B or C: ").upper()#Loops back to require correct input if input not contained within list
    if answer == "A":#Checks if input equals the correct answer
        print("Correct!")
        score = score + 1 #Increases the value of score by 1 for every correct answer
    else:
        print("Incorrect!")

    print("Which is the correct spelling?","\nA. Accommadayte","\nB. Accommodate","\nC. Acomodate")
    answer = input("Answer: ").upper()
    while answer not in ["A", "B", "C"]:
        answer = input("Enter A, B or C: ").upper()
    if answer == "B":
        print("Correct!")
        score = score + 1
    else:
        print("Incorrect!")

    print("Which is the correct spelling?","\nA. Necessary,","\nB. Nesessary","\nC. Neccessary")
    answer = input("Answer: ").upper()
    while answer not in ["A", "B", "C"]:
        answer = input("Enter A, B or C: ").upper()
    if answer == "A":
        print("Correct!")
        score = score + 1
    else:
        print("Incorrect!")

    print("Which is the correct spelling?","\nA. Embarass","\nB. Embaress","\nC. Embarrass")
    answer = input("Answer: ").upper()
    while answer not in ["A", "B", "C"]:
        answer = input("Enter A, B or C: ").upper()
    if answer == "C":
        print("Correct!")
        score = score + 1
    else:
        print("Incorrect!")

    print("Which is the correct spelling?","\nA. Separatte","\nB. Seperate","\nC. Separate")
    answer = input("Answer: ").upper()
    while answer not in ["A", "B", "C"]:
        answer = input("Enter A, B or C: ").upper()
    if answer == "C":
        print("Correct!")
        score = score + 1
    else:
        print("Incorrect!")



    return score


def geography_quiz():
    score = 0
    print("\nGeography Quiz", "\nTime to test your knowledge of capital cities!", "\nAnswers must be spelt correctly" "\n")

    print("What is the capital of Northern Ireland?")
    answer = input("Answer: ").upper()#Use of .uppper() for comparison against correct answer
    if answer == "BELFAST":
        print("Correct!")
        score = score + 1
    else:
        print("Incorrect!")

    print("What is the capital of England?")
    answer = input("Answer: ").upper()
    if answer == "LONDON":
           print("Correct!")
           score = score + 1
    else:
           print("Incorrect!")

    print("What is the capital of Scotland?")
    answer = input("Answer: ").upper()
    if answer == "EDINGBURGH":
           print("Correct!")
           score = score + 1
    else:
           print("Incorrect!")

    print("What is the capital of Wales?")
    answer = input("Answer: ").upper()
    if answer == "CARDIFF":
           print("Correct!")
           score = score + 1
    else:
           print("Incorrect!")

    print("What is the capital of Ireland?")
    answer = input("Answer: ").upper()
    if answer == "DUBLIN":
           print("Correct!")
           score = score + 1
    else:
           print("Incorrect!")

    return score

