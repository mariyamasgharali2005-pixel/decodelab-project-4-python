# ============================================
# PYTHON PROGRAMMING PROJECT 4
# GENERAL KNOWLEDGE QUIZ
# ============================================
print("=" * 50)
print("       GENERAL KNOWLEDGE QUIZ")
print("=" * 50)
print("\nAnswer the following 3 questions.")
print("Each correct answer gives you 1 point.\n")

score = 0

# ============================================
# QUESTION 1
# ============================================
print("Question 1:")
print("What is the capital of France?")
answer = input("Your answer: ")
# Input sanitization
answer = answer.strip().casefold()
if answer == "paris":
    print("Correct!\n")
    score += 1
else:
    print("Incorrect. The correct answer is Paris.\n")

# ============================================
# QUESTION 2
# ============================================
print("Question 2:")
print("Which planet is known as the Red Planet?")
answer = input("Your answer: ")
# Input sanitization
answer = answer.strip().casefold()
if answer == "mars":
    print("Correct!\n")
    score += 1
else:
    print("Incorrect. The correct answer is Mars.\n")

# ============================================
# QUESTION 3
# ============================================
print("Question 3:")
print("How many continents are there in the world?")
answer = input("Your answer: ")
# Input sanitization
answer = answer.strip().casefold()
if answer == "7" or answer == "seven":
    print("Correct!\n")
    score += 1
else:
    print("Incorrect. The correct answer is 7.\n")

# ============================================
# FINAL RESULT
# ============================================
print("=" * 50)
print("                 QUIZ RESULT")
print("=" * 50)
print(f"Your final score is: {score}/3")
if score == 3:
    print("Excellent! You got all answers correct.")
elif score == 2:
    print("Good job! You got 2 answers correct.")
elif score == 1:
    print("You got 1 answer correct. Keep practicing!")
else:
    print("You got 0 answers correct. Better luck next time!")

print("=" * 50)