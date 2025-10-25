import random
from termcolor import cprint

score = 0

quiz = [
    {
        "question": "What is the capital of France? ",
        "options": ["A. Berlin", "B. Madrid", "C. Paris", "D. Rome"],
        "answer": "C"
    },
    {
        "question": "Which planet is known as the red planet? ",
        "options": ["A. Earth", "B. Mars", "C. Jupiter", "D. Saturn"],
        "answer": "B"
    },
    {
        "question": "What is the larges ocean on earth? ",
        "options": ["A. Atlantic", "B. Indian", "C. Arctic", "D. Pacific"],
        "answer": "D"
    }
]

random.shuffle(quiz)

for index, item in enumerate(quiz, 1):
    print(f"Question {index}: {item["question"]}")
    for option in item["options"]:
        print(option)

    answer = input("Your answer: ").lower().strip()

    if answer == item["answer"]:
        cprint("Correct!", "green")
        score += 1
    else:
        cprint(f"Wrong! the correct answer is {item['answer']}", "red")

    print()

print(f"Quiz is over! Your final score is {score} out of {len(quiz)}")