from questions import * 
print("hello welcome to MBTI  Test.")
YN = input("Do you want to continue? y /n ")
if YN.lower() == "y":
    print("let's start")
    print("if you made a mistake , you will gust have 2 chances for each question ;)")
    questionNumbers = 88
    answer_list = []
    score = []
    scoreE = 0
    scoreI = 0
    scoreN = 0
    scoreS = 0
    scoreT = 0
    scoreF = 0
    scoreJ = 0
    scoreP = 0
    for i in range(questionNumbers):
        print(questionTab[i])
        answer = int(input("lotfan ba 1 , 2 javab bedeh!"))
        if answer == 1 or answer == 2:
            answer_list.append(answer)
        else:
            answer = int(input("you have one more chance 1 / 2?"))
            if answer == 1 or answer == 2:
                answer_list.append(answer)
            else:
                break
#answer_check:
scoreE = 0
scoreI = 0

scoreS = 0
scoreN = 0

scoreF = 0
scoreT = 0

scoreJ = 0
scoreP = 0

# E or I
for i in range(0, 25):
    if answer_list[i] == 1:
        scoreE += 1
    else:
        scoreI += 1

# S or N
for i in range(25, 44):
    if answer_list[i] == 1:
        scoreS += 1
    else:
        scoreN += 1

# F or T
for i in range(44, 68):
    if answer_list[i] == 1:
        scoreF += 1
    else:
        scoreT += 1

# J or P
for i in range(68, 88):
    if answer_list[i] == 1:
        scoreJ += 1
    else:
        scoreP += 1

print("E:", scoreE, "I:", scoreI)
print("S:", scoreS, "N:", scoreN)
print("F:", scoreF, "T:", scoreT)
print("J:", scoreJ, "P:", scoreP)

if scoreE > scoreI :
    score.append("E")
else:
    score.append("I")

if scoreS > scoreN :
    score.append("S")
else:
    score.append("N")

if scoreF > scoreT :
    score.append("F")
else:
    score.append("T")

if scoreJ > scoreP :
    score.append("J")
else:
    score.append("P")

delimiter = ''
results = delimiter.join(score)
print("===============" , results , "================")




