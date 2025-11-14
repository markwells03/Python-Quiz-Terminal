import json

# Load JSON file
with open("questions.json", "r") as file:
    questions = json.load(file)

score = 0

for q in questions:
    print("\n" + q["question"])
    for i, opt in enumerate(q["options"], start=1):
        print(f"{i}. {opt}")

    answer = input("Your answer: ")

    # Convert number input ---> actual option
    chosen = q["options"][int(answer) - 1]

    if chosen == q["answer"]:
        print("Correct!")
        score += 1
    else:
        print("Wrong!")
        print("Explanation:", q["explanation"])

print(f"\nYour final score: {score}/{len(questions)}")
input("\nPress Enter to exit...")
