# My Quiz

## Introduction

This is a three round quiz, the subjects being:

- Math - Addition
- English - Multiple choice spelling questions
- Geography - Single answer capital city questions

There are 3 rounds with a total score of 15/15

# User Documentation

## System Requirements

- Windows, macOS or Linux
- Python 3.
- A terminal or command prompt


## Installing Python

1. Visit (https://www.python.org/downloads/)
2. Download Python 3 for your operating system
3. Run the installer
5. Complete the installation

To check that you have python installed, open a
command prompt or terminal and enter:

```bash
python --version or python3 --version
```

## Downloading the quiz

1. Navigate to the GitHub repository (https://github.com/Parker-Matt/My_quiz)
2. Select the green **Code** button
3. Select **Download ZIP**
4. Extract the downloaded .zip file
5. Make sure the all the files are in the same folder if moving it from the extracted folder

## Running the Program

1. Navigate to the folder
2. Open a terminal within the folder
3. Run the main.py file


## How to Play

### Round 1 - Math

Answer five randomly generated addition questions. Type a whole number and press **Enter**

### Round 2 - English

Answer five multiple choice spelling questions. Type A, B or C and press **Enter**

### Round 3 - Geography

Answer five capital city quesstions. Type the name of the capital city you think is correct and press **Enter**

## Scoring

Each correct answer awards one point
At the end of the quiz, your score will be displayed for each round and the overall score for the whole quiz

Example:

```text
Your total score!
Math: 4 / 5
English: 3 / 5
Geography: 5 / 5
Total score: 12 / 15
```


# Technical Documentation

## Programming Language

The quiz has been made using Python 3

The program uses the `random` module
No other modules or packages are needed

## File Structure

```text
My_Quiz/
├── main.py
├── quiz.py
└── README.md
```

| File | Description |
| --- | --- |
| main.py | The main file for running the quiz and calculating the scores |
| quiz.py | This file contains each round function |
| README.md | This file contains the user and technical documentation |

## Program Structure

The `main.py` file imports three quiz functions from `quiz.py`

The program follows the following steps:

1. Imports the quiz functions from quiz.py
2. Displays an initial message to the user
3. Runs the math quiz function
4. Runs the english quiz function
5. Runs the geography quiz function
6. Calculates the total score
7. Displays the individual and the total scores


## Functions

The program uses three functions to separate each quiz round

| Function | Description |
| --- | --- |
| math_quiz() | Generates five random addition questions |
| english_quiz() | Displays five multiple choice spelling questions |
| geography_quiz() | Displays five capital city questions |

Each function returns it's total score to `main.py`

## Variables

| Variable | Data Type | Description |
| --- | --- | --- |
| num1 | Int | A randomly generated number |
| num2 | Int | A second randomly generated number |
| answer | Str | A variable that stores the input from the user |
| score | Int | A variable that stores the score for each round |
| math_score | Int | Stores the returned total math score |
| english_score | Int | Stores the returned total english score |
| geography_score | Int | Stores the returned total geography score |
| total | Int | Stores the combined score |



## Math Quiz

The math quiz function uses the `random` module to generate two random numbers between 1 and 20

```python
num1 = random.randint(1, 20)
num2 = random.randint(1, 20)
```

A `for` loop repeats the process five times

The users inputted answer is converted into an int data type and compared against the sum of the two random numbers to determine if it is correct or not

## English Quiz

The english quiz funtion presents five multiple choice spelling questions

The users answer is converted into uppercase using `.upper()`. This allows the user to enter either uppercase or lowercase letters in their input

A conditional statement checks whether the inputted answer is correct

## Geography Quiz

The geography quiz function consists of five questions which ask the user to name capital cities of countries, no possible answers are given, answers must be the correct spelling 

The users answer is converted into uppercase using `.upper()` and compared against the stored correct answer allowing the user to enter either uppercase or lowercase letters in their input

## Input Validation

Input validation is used within the math and english rounds

### Math Input Validation

The `.isdigit()` method checks whether the users input consists of digits, not allowing A-Z, or floats etc

```python
while not answer.isdigit():
    answer = input("Please enter a whole number: ")
```

The while loop continues until valid input is entered

### English Input Validation

A while loop checks whether the users answer is contained within a list of accepted answers

```python
while answer not in ["A", "B", "C"]:
    answer = input("Enter A, B or C: ").upper()
```

The loop continues until the user inputs A, B or C

## Scoring

Each function begins with a score of zero

```python
score = 0
```

When the user answers a question correctly, the score increases by one

```python
score = score + 1
```

At the end of each round, the score is returned

```python
return score
```

The individual scores are then added together within `main.py`

```python
total = math_score + english_score + geography_score
```

The program displays each individual score and the overall score

