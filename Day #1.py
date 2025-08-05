print("This is the first prototype of Character analysis project !")

questions =[
    "On 1-10, how organised are you ?",
    "on 1-10, how confident do you feel?",
    "on 1-10, how good are you at Maths>",
    "on 1-10, how long do you study>",
    "on 1-10, how much is your attention span>"
]

answers = []

for q in questions:
    while True:
        try:
            val = float(input(q))

            if 1 <= val <= 10:
                answers.append(val)
                break
            else:
                print("Enter a number between 1-10 only !")

        except ValueError:
            print("The value you entered is bad/wrong/invalid, please try again !")



print(answers)

