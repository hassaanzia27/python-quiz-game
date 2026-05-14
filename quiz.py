def main():
    questions = [
        {"question": "What is the capital of Pakistan?", "answer": "Islamabad"},
        {"question": "Who created Python", "answer": "Guido van Rossum"},
        {"question": "HTML stands for?", "answer": "HyperText Markup Language"},
        {"question": "What year did Pakistan become independent??", "answer": "1947"}
    ]
    score = 0
    for q in questions:
        print(f"\n{q['question']}")
        i = input("Enter your answer:")
        if i.strip().lower() == q["answer"].strip().lower():
            print("correct")
            score+=1
        else:
            print("wrong")
    print(f"\n You got {score} out of {len(questions)} correct")


main()