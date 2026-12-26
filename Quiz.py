score = 0

answer = input("What does CPU stand for? ").strip().lower()

if answer == "central processing unit":
    print("Correct!")
    score = score + 1
else:
    print("Wrong!")

answer = input("What does RAM stand for? ").strip().lower()

if answer == "random access memory":
    print("Correct!")
    score = score + 1
else:
    print("Wrong!")

answer = input("what does HTML stand for? ").strip().lower()

if answer == "hypertext markup language" :
     print("Correct!")
     score = score + 1
else:
     print("Wrong!")

print("Your score:", score)


