import json

def load_questions(filename="questions.json"):
    with open(filename, "r") as file:
        return json.load(file)

def run_quiz():
    questions = load_questions()
    score = 0
    
    print("\nWelcome to the Quiz Game!\n")
    
    for idx, q in enumerate(questions, 1):
        print(f"Q{idx}: {q['question']}")
        for i, option in enumerate(q["options"], 1):
            print(f"  {i}. {option}")
        while True:
            try:
                answer = int(input("Your answer (1-4): "))
                if 1 <= answer <= len(q["options"]):
                    break
                else:
                    print("Invalid option. Try again.")
            except:
                print("Please enter a number.")
        
        if q["options"][answer-1].lower() == q["answer"].lower():
            print("Correct!\n")
            score += 1
        else:
            print(f"Wrong! Correct answer: {q['answer']}\n")
    
    print(f"Quiz Completed! Your score: {score}/{len(questions)}\n")

if __name__ == "__main__":
    run_quiz()
