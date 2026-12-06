questions = [
    {
        "question":"What Is The Color Of The Sky ?",
        "choices": ["Read", "Blue", "Green"],
        "answer": 2
    },
    {
        "question":"How Many Days Are In A Week ?",
        "choices": ["5", "7", "10"],
        "answer": 2  
    },
    {
        "question":"What Is The Capital Of Egypt ?",
        "choices": ["Cairo", "Aswan", "Qena"],
        "answer": 1
    },
    {
        "question":"How Old Are You ?",
        "choices": ["20", "18", "25"],
        "answer": 1 
    },
    {
        "question":"How Many Months Are In A Year ?",
        "choices": ["10", "5", "12"],
        "answer": 3
    },
]
# print(questions)

def showQuestion(question):
    print(question["question"])
    for number in range(len(question["choices"])):
        print(number + 1, "-",question["choices"][number])
# showQuestion(questions[0])
# showQuestion(questions[1])
# showQuestion(questions[2])
# showQuestion(questions[3])
# showQuestion(questions[4])




def checkAnswer(question, answer):
    if answer == question["answer"]:
        print("Correct!")
        return 1
    else:
        print("Wrong!")
        return 0

score = 0
for question in questions:
    showQuestion(question)
    answer = int(input("Your Answer: "))
    score = score + checkAnswer(question, answer)
print("score:", score)
if score == 5:
    print("Excellent!")
elif score == 3:
    print("Good!")
else:
    print("Weak!")