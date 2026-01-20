import sys

print("Hello, and welcome to my UTC quiz!")
print()
print("Would you like to get started?")

score = 0
print()

user_answer = input('Type 1 to get started or 2 to quit: ')
print()


while user_answer != "1" and user_answer != "2":
    user_answer = input("Please type either 1 or 2: ")
    print()


if user_answer == '2':
    print("You have exited the program.")
    sys.exit() 

if user_answer == '1':
    print("Great!")
    print()


print("When was UTC founded?")


print("A. 1794")
print("B. 1873")
print("C. 1886")
print("D. 1915")
user_answer1 = input("Select your answer by typing A, B, C, or D: ")
print()


while user_answer1 != "A" and user_answer1 != "B" and user_answer1 != "C" and user_answer1 != "D":
    user_answer1 = input("Please select A, B, C, or D only (make sure it's capitalized): ")

match (user_answer1):
    case "A":
        print("Sorry, that's when UTK was founded!")
        print()
    case "B": 
        print("Sorry, that's when Vanderbilt was founded!")
        print()
    case "C":
        print("Correct! UTC was founded in 1886")
        score += 1
        print()
    case "D":
        print("Sorry, that's when Tennessee Tech was founded!")
        print()



print("Who is the Head of the Computer Science Department at UTC?")


print("A. Dr. Mengjun Xie")
print("B. Dr. Garrett Rose")
print("C. Dr. Gerald Gannod")
print("D. Dr. Padma Raghavan")
user_answer2 = input("Select your answer by typing A, B, C, or D: ")
print()

while user_answer2 != "A" and user_answer2 != "B" and user_answer2 != "C" and user_answer2 != "D":
    user_answer2 = input("Please select A, B, C, or D only (make sure it's capitalized): ")

match (user_answer2):
    case "A":
        print("Correct! That's the Head of the Computer Science department here at UTC!")
        score += 1
        print()
    case "B": 
        print("Sorry, That's the Head of the Computer Science department at UTK.")
        print()
    case "C":
        print("Sorry, That's the Head of the Computer Science department at Tennessee Tech.")
        score += 1
        print()
    case "D":
        print("Sorry, That's the Head of the Computer Science department at Vanderbilt.")
        print()

print("Which of the following is not a computer science concentration offered at UTC?")


print("A. Cyber Security")
print("B. Data Science")
print("C. Software Systems")
print("D. AI Engineering")
user_answer3 = input("Select your answer by typing A, B, C, or D: ")
print()

while user_answer3 != "A" and user_answer3 != "B" and user_answer3 != "C" and user_answer3 != "D":
    user_answer3 = input("Please select A, B, C, or D only (make sure it's capitalized): ")

match (user_answer3):
    case "A":
        print("No! UTC has a robust Cyber Security program.")
        print()
    case "B": 
        print("No! Data Science is my concentration!")
        print()
    case "C":
        print("No! Most UTC students are concentrating in Software Systems.")
        print()
    case "D":
        print("Correct! UTC does not have an AI Engineering program.")
        score += 1
        print()


print("That's the end of the quiz! See you later! :)")
print()

print(f"Your score: [{score}/3]")




























