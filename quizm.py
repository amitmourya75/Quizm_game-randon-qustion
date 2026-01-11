import random
import datetime
qustions_file = "qustions.txt"

class Qustions:
    def __init__(self,chapter,qustion,option,answer):
        self.chapter = chapter
        self.qustion = qustion
        self.option = option
        self.answer = answer

    def display(self):
        print(f"\nChapter: {self.chapter}")
        print(self.qustion)
        for opt in self.option:
            print(opt)
    def check(self,user_answer):
        return user_answer == self.answer
    
class Quiz:
    def __init__(self):
        self.qustions =[]
        self.score = 0 
    def load_qustions(self,filename):
        """LOADEDE QUSTIONS IN TXT FILE"""
        with open(filename, "r") as file:
            for line in file:
                parts = line.strip().split("|")
                chapter = parts[0].strip("[]")
                qustion = parts[1]
                option = parts[2:6]
                answer = parts[6]
                self.qustions.append(Qustions(chapter, qustion,option,answer))
    
    def start_quiz (self,chapter = None, num_qustions = 10 ):
        """Quizam start kare chapter filter"""
        if chapter:
            filterd = [q for q in self.qustions if q.chapter.lower() == chapter.lower()]
        else:
            filterd = self.qustions
        num_qustions= min(num_qustions, len(filterd))
        selected_qustions = random.sample(filterd,num_qustions)
            
        for q in selected_qustions:
            q.display()
            user_answer = input("Chose (A/B/C/D): ").upper()

            if q.check(user_answer):
                print("✔️ Correct Answer..")
                self.score+=1
            else:
                print(f"❌ Wrong Answer. corect answer is: {q.answer}")

        print("\n🎉 Quiz Over..")
        print(f"Your Score: {self.score} / {num_qustions}")
        precentage = (self.score / num_qustions)*100
        print(f"Percentage: {precentage}")
        if precentage >= 50:
            print("Result: PASS✔️")
        else:
            print("Result: Fail❌")
quizm = Quiz()
quizm.load_qustions("qustions.txt")     

print("Do you want select a chapter? (yes/no)")

chapter = input().lower()
if chapter == "yes":
    chapter_name = input("Enter chapter name(Basic/VARIABLES/oops/etc..):")
    quizm.start_quiz(chapter = chapter_name,num_qustions= 10)
else:
    quizm.start_quiz(num_qustions=10)
    