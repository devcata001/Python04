# CBT Test System
questions = {
    1: {
        "question": "What is 5 + 7?",
        "options": {"A": "10", "B": "11", "C": "12", "D": "13"},
        "answer": "C"
    },
    2: {
        "question": "What is 9 × 3?",
        "options": {"A": "27", "B": "21", "C": "24", "D": "26"},
        "answer": "A"
    },
    3: {
        "question": "What is 15 - 4?",
        "options": {"A": "9", "B": "10", "C": "11", "D": "12"},
        "answer": "C"
    },
    4: {
        "question": "What is 8²?",
        "options": {"A": "64", "B": "16", "C": "32", "D": "48"},
        "answer": "A"
    },
    5: {
        "question": "What is √81?",
        "options": {"A": "7", "B": "8", "C": "9", "D": "6"},
        "answer": "C"
    },
    6: {
        "question": "What is 6 x 7?",
        "options": {"A": "36", "B": "42", "C": "48", "D": "40"},
        "answer": "B"
    },
    7: {
        "question": "What is 100 ÷ 4?",
        "options": {"A": "20", "B": "30", "C": "25", "D": "40"},
        "answer": "C"
    },
    8: {
        "question": "What is 3³?",
        "options": {"A": "6", "B": "9", "C": "27", "D": "18"},
        "answer": "C"
    },
    9: {
        "question": "What is 14 + 6?",
        "options": {"A": "18", "B": "20", "C": "21", "D": "19"},
        "answer": "B"
    },
    10: {
        "question": "What is 50% of 200?",
        "options": {"A": "50", "B": "100", "C": "150", "D": "200"},
        "answer": "B"
    }
}

score = 0

print("=== CBT TEST ===\n")

for q_no, q_data in questions.items():
    print(f"Q{q_no}: {q_data['question']}")
    
    for option, value in q_data["options"].items():
        print(f"  {option}. {value}")
    
    user_answer = input("Your answer (A/B/C/D): ").upper()
    
    # Validate input
    while user_answer not in ["A", "B", "C", "D"]:
        user_answer = input("Invalid input. Enter A, B, C, or D: ").upper()
    
    if user_answer == q_data["answer"]:
        score += 1
        print("Correct!\n")
    else:
        print(f"Wrong! Correct answer is {q_data['answer']}\n")

print("=== TEST COMPLETE ===")
print(f"Your Score: {score}/10")