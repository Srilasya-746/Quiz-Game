#!/usr/bin/env python3
"""
quiz_game.py
Simple multiple-choice Quiz Game using basic Python.
Features:
 - loads questions from questions.py
 - input validation (A-D)
 - shuffles questions for variety
 - tracks score and percentage
 - shows grade (A/B/C etc.)
 - optionally saves high scores to scores.txt
"""

import random
import time
import os
from questions import QUESTIONS

SCORES_FILE = "scores.txt"

def clear_console():
    # best-effort console clear (works on Windows / Unix)
    os.system('cls' if os.name == 'nt' else 'clear')

def welcome():
    clear_console()
    print("="*60)
    print("            🎓 Welcome to the Quiz Game! 🎮")
    print("="*60)
    print("Instructions:")
    print("- You will be shown multiple-choice questions (A, B, C, D).")
    print("- Type the letter (A/B/C/D) for your answer and press Enter.")
    print("- To quit anytime type: quit")
    print("- Your score and grade will be shown at the end.")
    print("="*60)
    print()

def ask_to_start():
    while True:
        name = input("Enter your name (or press Enter to remain 'Player'): ").strip()
        if not name:
            name = "Player"
        print(f"Hello, {name}! Ready to start the quiz? (yes/no)")
        ready = input("> ").strip().lower()
        if ready in ("yes", "y"):
            return name
        if ready in ("no", "n"):
            print("No problem. Type 'quit' to exit or 'yes' to start when you're ready.")
        elif ready == "quit":
            return None
        else:
            print("Please type 'yes' or 'no'.")

def get_shuffled_questions(num_questions=None):
    qlist = QUESTIONS.copy()
    random.shuffle(qlist)
    if num_questions and isinstance(num_questions, int) and 1 <= num_questions <= len(qlist):
        qlist = qlist[:num_questions]
    return qlist

def ask_question(qdict, qnum, total):
    print(f"\nQuestion {qnum}/{total}:")
    print(qdict["q"])
    choices = qdict["choices"]
    labels = ["A", "B", "C", "D"]
    for lab, ch in zip(labels, choices):
        print(f"  {lab}. {ch}")
    # validate input
    while True:
        ans = input("Your answer (A/B/C/D): ").strip().upper()
        if ans == "QUIT":
            return "QUIT"
        if ans in labels:
            return ans
        print("Please enter A, B, C, or D (or type 'quit' to exit).")

def grade_score(score, total):
    pct = (score / total) * 100
    if pct >= 90:
        grade = "A"
    elif pct >= 75:
        grade = "B"
    elif pct >= 60:
        grade = "C"
    elif pct >= 40:
        grade = "D"
    else:
        grade = "F"
    return pct, grade

def save_score(name, score, total):
    pct, grade = grade_score(score, total)
    line = f"{time.strftime('%Y-%m-%d %H:%M:%S')} | {name} | {score}/{total} | {pct:.1f}% | Grade: {grade}\n"
    try:
        with open(SCORES_FILE, "a", encoding="utf-8") as f:
            f.write(line)
    except Exception as e:
        print(f"(Warning) Could not save score: {e}")

def show_high_scores(n=5):
    if not os.path.exists(SCORES_FILE):
        print("No scores recorded yet.")
        return
    print("\nRecent scores:")
    try:
        with open(SCORES_FILE, "r", encoding="utf-8") as f:
            lines = f.readlines()
        for line in lines[-n:]:
            print("  " + line.strip())
    except Exception as e:
        print(f"(Warning) Could not read scores: {e}")

def main():
    welcome()
    name = ask_to_start()
    if not name:
        print("Goodbye! See you next time.")
        return

    # choose how many questions
    total_available = len(QUESTIONS)
    print(f"\nThere are {total_available} available questions.")
    while True:
        choice = input(f"How many questions would you like? (1-{total_available}, or press Enter for all): ").strip()
        if choice.lower() == "quit":
            print("Goodbye!")
            return
        if choice == "":
            num = total_available
            break
        if choice.isdigit():
            num = int(choice)
            if 1 <= num <= total_available:
                break
        print("Please enter a valid number or press Enter.")

    qlist = get_shuffled_questions(num_questions=num)
    score = 0
    qnum = 0

    for q in qlist:
        qnum += 1
        ans = ask_question(q, qnum, num)
        if ans == "QUIT":
            print("Quiz aborted.")
            break
        correct = q["answer"].upper()
        if ans == correct:
            print("Correct! ✅")
            score += 1
        else:
            correct_text = q["choices"][ord(correct) - ord("A")]
            print(f"Wrong ❌  The correct answer was {correct}: {correct_text}")

    # Final stats
    print("\n" + "="*40)
    print("Quiz finished.")
    print(f"Player: {name}")
    print(f"Score: {score}/{num}")
    pct, grade = grade_score(score, num)
    print(f"Percentage: {pct:.1f}%")
    print(f"Grade: {grade}")
    print("="*40)

    # Save score option
    while True:
        save = input("Save score to high scores? (yes/no): ").strip().lower()
        if save in ("yes", "y"):
            save_score(name, score, num)
            print("Score saved.")
            break
        if save in ("no", "n"):
            break
        print("Please answer yes or no.")

    # show recent scores
    show_high_scores(n=5)

    print("\nThanks for playing! 🎉")

if __name__ == "__main__":
    main()
