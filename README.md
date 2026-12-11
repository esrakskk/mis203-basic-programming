# MIS203 Basic Programming

**Name:** Esra Kaşık  
**Student Number:** 2404109906  
**Department:** Management Information Systems  
**Course Name:** MIS203 Basic Programming  

---

### AI Tool Usage

* **AI Tool Used:** Gemini
* **Prompt Used:** "Write a simple Python script that asks the user for their Name, Department, Age, and Career Goal using input(), then prints a formatted Student Profile."
* **What did you change?:** I added the `\n` newline character in the print statement to create extra spacing before the profile output. I also customized the user prompt messages to make them clearer.

  ## Week 02

* AI Tool Used: ChatGPT

* Prompt Used: Create a simple Python grade calculator program using a while True loop and break. The program should ask for a student name and score, validate the score between 0 and 100, calculate the letter grade, use continue for invalid scores, and print the total number of students and average score.

* What did you change? I tested the program with different student names and scores. I also checked the invalid score and quit options.

* What does break do in your program? The break statement stops the while loop when the user enters q.

## Week 03

* **AI Tool Used:** ChatGPT
* **Prompt Used:** Help me create a Python cinema ticket office program using input, type conversion, f-strings, loops, conditions (if/elif/else), and input validation. The program should calculate ticket prices based on age, day, and student status, apply the discount rules in the correct order, and print a summary of tickets sold, total revenue, average price, and free tickets.
* **What did you change?** I used the suggested structure and adapted the code to the assignment requirements. I also checked the input validation and ticket discount rules.
* **Tests:**

  1. Input: Age 20, weekday, student yes → `Zeynep: 140.00 TRY (Student)`
  2. Input: Age 5, weekend, student no → `Can: 0.00 TRY (Free)`
  3. Input: Age 12, weekday, student yes → `Deniz: 120.00 TRY (Child)`
* **Why does the order of the rules matter?** The rules must be checked in the given order because one customer can meet more than one condition. For example, a 10-year-old student must be classified as Child because the Child rule comes before the Student rule.

## Week 04 - Book Recommendation Program
### AI Usage
- **AI Tool Used:** ChatGPT
- **Purpose:** To get help with the program structure, Python libraries, and code explanations.
- **What did I change?** I selected the book genres and titles and reviewed the code to understand how the program works.

### Description
This Python program recommends a random book based on the user's chosen genre. Users can choose from seven genres and request another recommendation or quit the program.

### Libraries Used
- `random`: Selects a random book from the chosen genre.
- `time`: Adds a short waiting effect before displaying the recommendation.

### Concepts Used
- Dictionaries and lists
- User input
- `if`, `elif`, and `else`
- `while` loops
- `for` loops
- `break` and `continue`


# Week 08 - Campus Cafe Order Desk

## 1. AI Tool Used

I used ChatGPT as an AI tool.

I was able to complete the first parts of the assignment by myself. However, some parts became more challenging. I asked ChatGPT to provide the code with explanations. First, I requested the code, and then I asked for step-by-step explanations. I also asked ChatGPT to explain Python concepts as if Python were a new language that I was learning.

## 2. Prompt Used

I asked ChatGPT to help me complete the Campus Cafe Order Desk project. I requested beginner-friendly code examples and step-by-step explanations. I also asked it to explain the purpose of each class, method, function, and file operation so that I could understand the logic instead of only memorizing the code.

## 3. Changes Made

- Organized the project into three Python files: `main.py`, `cafe.py`, and `storage.py`.
- Created the menu file with six products from three different categories.
- Implemented menu loading, order processing, stock updates, and report generation.
- Reviewed the code and made sure the different modules worked together.

## 4. Testing

The program was tested with different commands and inputs.

- Tested displaying the menu and checking product information.
- Created orders using valid product codes and quantities.
- Tested invalid product codes and insufficient stock.
- Checked order history after creating orders.
- Generated a report and checked the saved report file.
- Checked whether product stocks were updated after successful orders.
