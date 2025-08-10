from datetime import datetime
current_datetime = datetime.now()

# --- listsfor command possibilities ---
exist = ["exist", "bye", "out", "end", "done"]
math = ["math", "mathmatics", "calc", "calculation"]
time = ["date", "day", "time", "month", "year", "clock"]
ask = ["ask", "question", "questions", "wondering", "chat"]

# --- dic to store the questions ---
questions_and_answers = {"what is your name": "My name is Chatbot."}

name = input("Enter your name: \n")
print(f"hi {name}, how can I help you today?\n math     time     ask")
decision = input()
while decision not in exist:
    if decision in math:
        print("What do you want?\n1. Addition\n2. Subtraction\n3. Multiplication\n4. Division\n")
        try:
            operation = int(input())
            num1 = int(input("the first number : "))
            num2 = int(input("the secound number : "))
            
            if operation == 1:
                print(f"sum = {num1 + num2}")
            elif operation == 2:
                print(f"sub = {num1 - num2}")
            elif operation == 3:
                print(f"multi = {num1 * num2}")
            elif operation == 4:
                while num2 == 0:
                    print("you can't divide something into zero try again")
                    num2 = int(input("the second number : "))
                print(f"div = {num1 / num2}")
            else:
                print(f"{name}, you entered a wrong number {operation} is not in the list \n i can't help you any more")
        except ValueError:
            print("Invalid input. Please enter numbers for the operation.")

# ----------- end of the math part -----------
    elif decision in time:
        formatted_datetime = current_datetime.strftime("%B %d, %Y %H:%M:%S")
        print("Current date and time:", formatted_datetime)

# ----------- end of the time part -----------
    elif decision in ask:
        print("What would you like to know? You can ask a question or teach me something new.")
        question = input("Ask a question: ")
        
        if question in questions_and_answers:
            print(questions_and_answers.get(question))
        else:
            print(f"I'm sorry, I don't know the answer,\nWhat should I say?")
            answer = input("Provide an answer: ")
            questions_and_answers[question] = answer
            print("Okay, I've saved that in my memory.")

# ----------- end of the chat  -------------
    else:
        print(f"Sorry, {name}, I don't understand '{decision}'. Please choose from 'math', 'time', or 'ask'.")
    
    # This single line handles the next decision prompt for all cases.
    decision = input("Anything else? Type 'bye' to exit.\n")

if decision in exist:
    print(f"Okay, bye {name}. Have a great day!")