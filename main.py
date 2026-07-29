import json
import random


def load_questions():
    with open("questions.json", "r") as file:
        questions = json.load(file)

    random.shuffle(questions)
    return questions


def load_high_score():
    with open("highscore.txt", "r") as file:
        return int(file.read())


def save_high_score(score):
    with open("highscore.txt", "w") as file:
        file.write(str(score))


def show_question(question, question_number, total_questions):
    print(f"\nQuestion {question_number}/{total_questions}")
    print(question["question"])

    for option in question["options"]:
        print(option)

    print()


def get_valid_answer():
    valid_answers = ["a", "b", "c", "d"]

    while True:
        user_answer = input("Enter your answer (a/b/c/d): ").lower()

        if user_answer in valid_answers:
            return user_answer

        print("Invalid option. Try again.")


def check_answer(user_answer, question):
    if user_answer == question["answer"]:
        print("✅ Correct!\n")
        return True

    print("❌ Wrong!")

    for option in question["options"]:
        if option.startswith(question["answer"]):
            print(f"Correct option: {option}")

    print()
    return False


def show_result(score, total_questions, high_score):
    percentage = (score / total_questions) * 100

    print("\n========== QUIZ FINISHED ==========")
    print(f"Your Score    : {score}/{total_questions}")
    print(f"Highest Score : {high_score}/{total_questions}")
    print(f"Percentage    : {percentage:.2f}%")

    if percentage >= 80:
        print("Grade         : Excellent 🏆")
    elif percentage >= 60:
        print("Grade         : Good 👍")
    else:
        print("Grade         : Keep Practicing 💪")


def play_quiz():

    quiz = load_questions()

    score = 0

    for question_number, question in enumerate(quiz, start=1):

        show_question(question, question_number, len(quiz))

        user_answer = get_valid_answer()

        if check_answer(user_answer, question):
            score += 1


    high_score = load_high_score()

    if score > high_score:
        save_high_score(score)
        high_score = score

    show_result(score, len(quiz), high_score)


while True:
    play_quiz()

    choice = input("\nPlay again? (y/n): ").lower()

    if choice != "y":
        print("Thanks for playing!")
        break
