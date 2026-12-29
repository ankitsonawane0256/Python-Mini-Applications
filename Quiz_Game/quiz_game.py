questions = [
    {
        "question": "Which language is used for Python programming?",
        "options": ["A. Python", "B. Java", "C. C++", "D. HTML"],
        "answer": "A"
    },
    {
        "question": "Which keyword is used to define a function in Python?",
        "options": ["A. function", "B. def", "C. fun", "D. define"],
        "answer": "B"
    },
    {
        "question": "Which data type stores True or False?",
        "options": ["A. String", "B. Integer", "C. Boolean", "D. Float"],
        "answer": "C"
    },
    {
        "question": "Which symbol is used for comments in Python?",
        "options": ["A. //", "B. /*", "C. #", "D. --"],
        "answer": "C"
    },
    {
        "question": "Which function is used to display output?",
        "options": ["A. display()", "B. print()", "C. show()", "D. output()"],
        "answer": "B"
    }
]


def start_quiz():
    score = 0

    print("===== PYTHON QUIZ =====")

    for number, question in enumerate(questions, start=1):
        print("\nQuestion", number)
        print(question["question"])

        for option in question["options"]:
            print(option)

        answer = input("Enter your answer: ").upper()

        if answer == question["answer"]:
            print("Correct! ✓")
            score += 1
        else:
            print("Wrong!")
            print("Correct answer:", question["answer"])

    print("\n===== QUIZ RESULT =====")
    print("Your Score:", score, "/", len(questions))

    percentage = (score / len(questions)) * 100
    print("Percentage:", percentage, "%")

    if percentage >= 80:
        print("Excellent!")
    elif percentage >= 50:
        print("Good Job!")
    else:
        print("Keep Practicing!")


start_quiz()