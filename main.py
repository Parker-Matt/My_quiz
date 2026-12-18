#Main program file

#Import functions from quiz.py
from quiz import (
math_quiz, 
english_quiz,
geography_quiz)

print("Welcome to my quiz!", "\nThere are 3 sets of 5 questions covering the topics of Math, English and Geography", "\nPut your thinking hat on, first up is the...")

#Gets the returned value/score from each function
math_score = math_quiz()
english_score = english_quiz()
geography_score = geography_quiz()

#Adds the values of each score to a total
total = math_score + english_score + geography_score

print("\nYour total score!")

#Prints individual scores and total score
print("Math:", math_score, "/ 5")
print("English:", english_score, "/ 5")
print("Geography:", geography_score, "/ 5")

print("Total score:", total, "/ 15")
