# project_easy == 1



#OUIZ GAME 

#welcome line

print ("Welcome to the computer quiz!")

playing = input("do you want to play? ")


# make the function to ask the user to play the game or not?

if playing.lower() != "yes":
    print("thankyou")
    quit()

#user say yes then start the game

print ("okay lets play the game :)")


score = 0

#ask the question

question1 = input("what does CPU stand for? ")
if question1.lower() == "central processing unit":
    print("correct!")
    score +=1
else:
    print("incorrect!")


#ask the question

question2 = input("what does GPU stand for? ")
if question2.lower() == "graphic processing unit":
    print("correct!")
    score +=1
else:
    print("incorrect!")


#ask the question

question3 = input("what does UPS stand for? ")
if question3.lower() == "uninterruptible power supply":
    print("correct!")
    score +=1
else:
    print("incorrect!")


#ask the question

question4 = input("what does RAM stand for? ")
if question4.lower() == "random access memory":
    print("correct!")
    score +=1
else:
    print("incorrect!")


print("You got " + str(score) + " question correct!")
print("You got " + str((score /4 )*100) + "%")
