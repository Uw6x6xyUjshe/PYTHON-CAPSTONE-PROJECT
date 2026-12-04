import json
import csv
import os
import uuid
from datetime import datetime

import numpy as np
import pandas as pd


QUESTION_FILE = "question_bank.json"
RESULT_FILE = "quiz_results.csv"


def create_question_bank():

    questions = [
        {
            "id": "Q01",
            "topic": "Python",
            "question": "Who developed Python?",
            "options": ["Dennis Ritchie", "Guido van Rossum",
                        "James Gosling", "Bjarne Stroustrup"],
            "answer": 2
        },
        {
            "id": "Q02",
            "topic": "Python",
            "question": "Which symbol is used for comments in Python?",
            "options": ["//", "#", "/* */", "<!-- -->"],
            "answer": 2
        },
        {
            "id": "Q03",
            "topic": "Python",
            "question": "Which data type stores True or False?",
            "options": ["int", "str", "bool", "float"],
            "answer": 3
        },
        {
            "id": "Q04",
            "topic": "Python",
            "question": "Which function is used to display output?",
            "options": ["input()", "print()", "display()", "show()"],
            "answer": 2
        },
        {
            "id": "Q05",
            "topic": "Python",
            "question": "Which keyword is used to define a function?",
            "options": ["function", "define", "def", "fun"],
            "answer": 3
        },
        {
            "id": "Q06",
            "topic": "Python",
            "question": "Which collection is ordered and mutable?",
            "options": ["Tuple", "Set", "List", "String"],
            "answer": 3
        },
        {
            "id": "Q07",
            "topic": "Python",
            "question": "What is the output of 10 // 3?",
            "options": ["3.33", "3", "1", "0"],
            "answer": 2
        },
        {
            "id": "Q08",
            "topic": "Python",
            "question": "Which keyword is used for loops?",
            "options": ["repeat", "loop", "for", "iterate"],
            "answer": 3
        },
        {
            "id": "Q09",
            "topic": "Python",
            "question": "Which method adds an element to a list?",
            "options": ["add()", "append()", "insert_end()", "push()"],
            "answer": 2
        },
        {
            "id": "Q10",
            "topic": "Python",
            "question": "What is the index of the first element in a list?",
            "options": ["1", "-1", "0", "2"],
            "answer": 3
        },
        {
            "id": "Q11",
            "topic": "Computer Science",
            "question": "What does CPU stand for?",
            "options": ["Central Processing Unit",
                        "Computer Personal Unit",
                        "Central Program Utility",
                        "Control Processing User"],
            "answer": 1
        },
        {
            "id": "Q12",
            "topic": "Computer Science",
            "question": "Which is known as the brain of a computer?",
            "options": ["RAM", "Hard Disk", "CPU", "Monitor"],
            "answer": 3
        },
        {
            "id": "Q13",
            "topic": "Computer Science",
            "question": "What is the full form of RAM?",
            "options": ["Read Access Memory",
                        "Random Access Memory",
                        "Run Access Module",
                        "Random Active Memory"],
            "answer": 2
        },
        {
            "id": "Q14",
            "topic": "Computer Science",
            "question": "Which number system uses only 0 and 1?",
            "options": ["Decimal", "Octal", "Hexadecimal", "Binary"],
            "answer": 4
        },
        {
            "id": "Q15",
            "topic": "Computer Science",
            "question": "Which of these is an operating system?",
            "options": ["Python", "Windows", "Google", "HTML"],
            "answer": 2
        },
        {
            "id": "Q16",
            "topic": "Computer Science",
            "question": "What does URL stand for?",
            "options": ["Uniform Resource Locator",
                        "Universal Record Link",
                        "User Resource Location",
                        "Uniform Reference Link"],
            "answer": 1
        },
        {
            "id": "Q17",
            "topic": "Computer Science",
            "question": "Which device is used to input text?",
            "options": ["Monitor", "Printer", "Keyboard", "Speaker"],
            "answer": 3
        },
        {
            "id": "Q18",
            "topic": "Computer Science",
            "question": "Which of these is an output device?",
            "options": ["Mouse", "Keyboard", "Scanner", "Monitor"],
            "answer": 4
        },
        {
            "id": "Q19",
            "topic": "Computer Science",
            "question": "What does HTML stand for?",
            "options": ["Hyper Text Markup Language",
                        "High Text Machine Language",
                        "Hyper Transfer Main Language",
                        "Home Tool Markup Language"],
            "answer": 1
        },
        {
            "id": "Q20",
            "topic": "Computer Science",
            "question": "Which language is mainly used for styling web pages?",
            "options": ["Python", "CSS", "SQL", "C"],
            "answer": 2
        },
        {
            "id": "Q21",
            "topic": "Programming",
            "question": "Which operator checks equality in Python?",
            "options": ["=", "==", "!=", "<="],
            "answer": 2
        },
        {
            "id": "Q22",
            "topic": "Programming",
            "question": "Which statement handles exceptions?",
            "options": ["if-else", "for", "try-except", "while"],
            "answer": 3
        },
        {
            "id": "Q23",
            "topic": "Programming",
            "question": "Which data structure stores key-value pairs?",
            "options": ["List", "Tuple", "Dictionary", "String"],
            "answer": 3
        },
        {
            "id": "Q24",
            "topic": "Programming",
            "question": "What does len() return?",
            "options": ["Length", "Largest value", "Smallest value", "Data type"],
            "answer": 1
        },
        {
            "id": "Q25",
            "topic": "Programming",
            "question": "Which loop executes while a condition is true?",
            "options": ["for", "while", "if", "switch"],
            "answer": 2
        },
        {
            "id": "Q26",
            "topic": "Programming",
            "question": "Which keyword stops a loop immediately?",
            "options": ["stop", "exit", "break", "continue"],
            "answer": 3
        },
        {
            "id": "Q27",
            "topic": "Programming",
            "question": "Which library is commonly used for numerical calculations?",
            "options": ["NumPy", "Flask", "Tkinter", "Requests"],
            "answer": 1
        },
        {
            "id": "Q28",
            "topic": "Programming",
            "question": "Which library is used for data analysis?",
            "options": ["Turtle", "Pandas", "Random", "OS"],
            "answer": 2
        },
        {
            "id": "Q29",
            "topic": "Programming",
            "question": "Which file format is commonly used to store structured data?",
            "options": ["MP3", "JPG", "JSON", "EXE"],
            "answer": 3
        },
        {
            "id": "Q30",
            "topic": "Programming",
            "question": "Which library is used to create graphs in Python?",
            "options": ["Matplotlib", "Math", "OS", "CSV"],
            "answer": 1
        }
    ]

    try:
        with open(QUESTION_FILE, "w", encoding="utf-8") as file:
            json.dump(questions, file, indent=4)

        print("Question bank created successfully!")

    except OSError as error:
        print("Error creating question bank:", error)


def load_questions():

    try:
        with open(QUESTION_FILE, "r", encoding="utf-8") as file:
            questions = json.load(file)

        if not isinstance(questions, list) or len(questions) == 0:
            raise ValueError("Question bank is empty or invalid.")

        for question in questions:
            if (
                not isinstance(question, dict)
                or not all(key in question for key in
                           ["id", "topic", "question", "options", "answer"])
                or len(question["options"]) != 4
                or question["answer"] not in [1, 2, 3, 4]
            ):
                raise ValueError("Invalid question format in JSON.")

        return questions

    except FileNotFoundError:
        print("Question bank not found. Creating a new one...")
        create_question_bank()
        return load_questions()

    except (json.JSONDecodeError, ValueError) as error:
        print("Question bank error:", error)
        return []


def save_results(rows):

    try:
        file_exists = os.path.exists(RESULT_FILE)

        with open(RESULT_FILE, "a", newline="", encoding="utf-8") as file:

            fieldnames = [
                "attempt_id",
                "date_time",
                "student_name",
                "question_id",
                "topic",
                "question",
                "selected_option",
                "correct_option",
                "is_correct",
                "total_questions",
                "score",
                "percentage"
            ]

            writer = csv.DictWriter(file, fieldnames=fieldnames)

            if not file_exists or os.path.getsize(RESULT_FILE) == 0:
                writer.writeheader()

            writer.writerows(rows)

        print("\nYour result has been saved successfully!")

    except OSError as error:
        print("Error saving results:", error)


class Quiz:

    def __init__(self, questions):
        self.questions = questions

    def start_quiz(self):

        print("\n" + "=" * 45)
        print("           START YOUR QUIZ")
        print("=" * 45)

        student_name = input("Enter your name: ").strip()

        if not student_name:
            print("Name cannot be empty!")
            return

        attempt_id = str(uuid.uuid4())[:8]
        correct_count = 0
        rows = []

        total = len(self.questions)
        date_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        print("\nWelcome,", student_name)
        print("Total Questions:", total)
        print("There is no time limit. Good luck!")

        for index, question in enumerate(self.questions, start=1):

            print("\n" + "-" * 45)
            print(f"Question {index}/{total}")
            print(question["question"])

            for option_number, option in enumerate(
                question["options"], start=1
            ):
                print(f"{option_number}. {option}")

            while True:
                try:
                    answer = int(input("Enter your answer (1-4): "))

                    if answer not in [1, 2, 3, 4]:
                        raise ValueError(
                            "Please enter a number between 1 and 4."
                        )

                    break

                except ValueError as error:
                    print("Invalid answer!", error)

            correct_answer = question["answer"]
            is_correct = answer == correct_answer

            if is_correct:
                print("Correct answer!")
                correct_count += 1
            else:
                print(
                    "Wrong answer! Correct option:",
                    correct_answer
                )

            rows.append({
                "attempt_id": attempt_id,
                "date_time": date_time,
                "student_name": student_name,
                "question_id": question["id"],
                "topic": question["topic"],
                "question": question["question"],
                "selected_option": answer,
                "correct_option": correct_answer,
                "is_correct": is_correct,
                "total_questions": total,
                "score": None,
                "percentage": None
            })

        percentage = (correct_count / total) * 100

        for row in rows:
            row["score"] = correct_count
            row["percentage"] = round(percentage, 2)

        print("\n" + "=" * 45)
        print("              QUIZ RESULT")
        print("=" * 45)

        print("Student Name:", student_name)
        print("Correct Answers:", correct_count)
        print("Wrong Answers:", total - correct_count)
        print("Total Questions:", total)
        print("Final Score:", f"{percentage:.2f}%")

        if percentage >= 80:
            print("Performance: Excellent!")
        elif percentage >= 60:
            print("Performance: Good!")
        elif percentage >= 40:
            print("Performance: Average")
        else:
            print("Performance: Needs Improvement")

        print("=" * 45)

        save_results(rows)


def show_analytics():

    try:
        if not os.path.exists(RESULT_FILE):
            print("\nNo quiz attempts found yet!")
            return

        df = pd.read_csv(RESULT_FILE)

        if df.empty:
            print("\nNo results available!")
            return

        attempts = df.drop_duplicates(subset="attempt_id").copy()

        attempts["score"] = pd.to_numeric(
            attempts["score"], errors="coerce"
        )

        attempts["percentage"] = pd.to_numeric(
            attempts["percentage"], errors="coerce"
        )

        df["is_correct"] = (
            df["is_correct"].astype(str).str.lower() == "true"
        )

        print("\n" + "=" * 55)
        print("              RESULT ANALYTICS")
        print("=" * 55)

        print("\nTOTAL QUIZ ATTEMPTS:", len(attempts))
        print("UNIQUE STUDENTS:", attempts["student_name"].nunique())
        print("AVERAGE SCORE:",
              round(np.mean(attempts["percentage"]), 2), "%")
        print("HIGHEST SCORE:",
              round(np.max(attempts["percentage"]), 2), "%")
        print("LOWEST SCORE:",
              round(np.min(attempts["percentage"]), 2), "%")
        print("STANDARD DEVIATION:",
              round(np.std(attempts["percentage"]), 2))

        print("\n--- STUDENT-WISE PERFORMANCE ---")

        student_analysis = attempts.groupby(
            "student_name"
        ).agg(
            attempts=("attempt_id", "count"),
            average_score=("percentage", "mean"),
            highest_score=("percentage", "max")
        ).round(2)

        print(student_analysis.to_string())

        print("\n--- QUESTION-WISE PERFORMANCE ---")

        question_analysis = df.groupby(
            ["question_id", "question"]
        ).agg(
            total_attempts=("is_correct", "count"),
            correct_answers=("is_correct", "sum")
        )

        question_analysis["accuracy"] = (
            question_analysis["correct_answers"]
            / question_analysis["total_attempts"] * 100
        ).round(2)

        print(question_analysis.to_string())

        accuracy = question_analysis["accuracy"]
        average = np.mean(attempts["percentage"])
        highest = np.max(attempts["percentage"])
        lowest = np.min(attempts["percentage"])

        easiest_question = accuracy.idxmax()
        hardest_question = accuracy.idxmin()

        report = f"""
ONLINE QUIZ APPLICATION - PERFORMANCE REPORT
=============================================

Total Quiz Attempts: {len(attempts)}
Unique Students: {attempts['student_name'].nunique()}

Average Score: {average:.2f}%
Highest Score: {highest:.2f}%
Lowest Score: {lowest:.2f}%

Easiest Question: {easiest_question[0]}
Hardest Question: {hardest_question[0]}

FINDINGS:
1. The average score of all attempts is {average:.2f}%.
2. The highest recorded score is {highest:.2f}%.
3. The lowest recorded score is {lowest:.2f}%.
4. Question {easiest_question[0]} has the highest accuracy.
5. Question {hardest_question[0]} has the lowest accuracy.

CONCLUSION:
The quiz analytics help evaluate student performance,
identify difficult questions and understand score distribution.

=============================================
End of Report
"""

        with open("quiz_report.txt", "w", encoding="utf-8") as file:
            file.write(report)

        print("\n" + report)
        print("Report saved as quiz_report.txt")

    except (OSError, pd.errors.EmptyDataError, KeyError,
            ValueError, TypeError) as error:

        print("\nUnable to generate analytics:", error)


def main():

    print("\n" + "=" * 55)
    print("       ONLINE QUIZ APPLICATION")
    print("           WITH RESULT ANALYTICS")
    print("=" * 55)

    questions = load_questions()

    if not questions:
        print("Unable to load questions. Please check the JSON file.")
        return

    quiz = Quiz(questions)

    while True:

        print("\n------------- MAIN MENU -------------")
        print("1. Start Quiz")
        print("2. View Result Analytics")
        print("3. Exit")
        print("-------------------------------------")

        try:
            choice = int(input("Enter your choice (1-3): "))

            if choice == 1:
                quiz.start_quiz()

            elif choice == 2:
                show_analytics()

            elif choice == 3:
                print("\nThank you for using the Quiz Application!")
                print("Goodbye!")
                break

            else:
                print("Invalid choice! Please select 1, 2 or 3.")

        except ValueError:
            print("Invalid input! Please enter a number.")

        except (EOFError, KeyboardInterrupt):
            print("\nApplication closed.")
            break


if __name__ == "__main__":
    main()