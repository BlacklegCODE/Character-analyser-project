#this is day 2 of the character analysis project ! today i converted the question array to dictionary to print answers as key,value pairs


questions=[
    "question one",
    "question two",
    "question three",
    "question four"
]

answers = {}
for q in questions:
    vals = float(input(q))
    while True:
        try:
            if 1<=vals<=10:
                answers[q] = vals
                break
            else:
                print("Entered invalid input you !")
        except ValueError:
            print("Theres a value error here somehow")

for questions, inputs in answers.items():
    print(f"{questions} ->{inputs}")
