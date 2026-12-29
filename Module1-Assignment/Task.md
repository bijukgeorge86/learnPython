# 🐍 PYTHON PROGRAMMING — MODULE END ASSIGNMENT 1

> **Assignment Title:** **Student Grade Management System**

---

## 📌 Problem Statement

Design and implement a Python program that simulates a **Student Grade Management System** using functions and control structures.

**Objectives — reinforce your understanding of:**

- Writing and calling user-defined functions
- Using control flow statements (`if-elif-else`)
- Applying basic input validation
- Structuring clean and readable code

---

## 📋 Assignment Task Overview

You are required to:

1. **Define a function `calculate_average(marks)`** that:
   - Accepts a list of 5 numeric marks (between `0` and `100`).
   - Returns the average of these marks.

2. **Define another function `get_grade(average)`** that:
   - Accepts the average mark as input.
   - Returns the grade based on the following criteria:
     - **A** for `average ≥ 90`
     - **B** for `80 ≤ average < 90`
     - **C** for `70 ≤ average < 80`
     - **D** for `60 ≤ average < 70`
     - **F** for `average < 60`

3. **In the main program:**
   - Prompt the user to enter marks for 5 subjects.
   - Validate that each mark is a number between `0` and `100`.
   - Use the defined functions to calculate the average and determine the grade.
   - Display both the average and the final grade.

---

## 💻 Sample Inputs & Output

```text
Enter marks for 5 subjects: 85 90 78 88 92
Average Marks: 86.6
Grade: B
```

---

## 📦 Deliverables

- A complete Python script (`.py` file) implementing the system
- Inline comments explaining logic and flow
- Sample input and output demonstration
- A brief one-page summary highlighting your approach, validation logic, and learning outcomes

---

## 🎯 Skills to be Evaluated and Mapping

| Assignment Section | Core Skill | Sub-Skill | Expected Proficiency |
| :--- | :--- | :--- | :--- |
| **Input Validation & Data Entry** | Basic Syntax | Input Handling, Type Conversion, Range Checking | Beginner |
| **Grade Calculation Logic** | Control Flow | Conditional Statements (`if-elif-else`), Logical Operators | Intermediate |
| **Data Storage & Processing** | Data Structures | Lists for Storing Marks, Iteration | Intermediate |
| **Function Design** | Functional Programming | User-Defined Functions (`calculate_average()`, `get_grade()`) | Intermediate |
| **Code Modularity** | Program Structure | Separation of Logic into Reusable Components | Intermediate |
| **Output Formatting** | Presentation | Displaying Average and Grade with Proper Formatting | Beginner |
| **Error Handling** | Robustness | Input Validation, Preventing Invalid Data Entry | Intermediate |
| **Code Readability** | Communication | Meaningful Names, Indentation, Comments | Beginner |

---

## 📊 Rubric & Mark Allocation (Total: 25 Marks)

| Skill / Component | Full Marks | Criteria for Full Marks | Partial Credit Description | Partial Credit Marks Range |
| :--- | :---: | :--- | :--- | :---: |
| **Input & Validation** | 3 | All inputs correctly handled, validated (0–100 range), numeric type ensured | Minor validation errors or missing edge-case checks | 1.5 – 2.1 |
| **Control Structures** | 4 | All `if-elif-else` statements correctly used for grade classification | Some logical conditions incorrect or missing | 2 – 2.8 |
| **Data Handling (Lists)** | 3 | List used effectively for storing marks and computing average | Partial or improper use of list operations | 1.5 – 2.1 |
| **Function Usage** | 4 | Functions (`calculate_average`, `get_grade`) correctly defined, reusable, and modular | Functions defined but lack proper modularity or clarity | 2 – 2.8 |
| **Output Formatting** | 2 | Output (average, grade) displayed clearly and accurately | Output incomplete or poorly formatted | 1 – 1.4 |
| **Error Handling** | 3 | Proper handling of invalid inputs using conditions or exceptions | Limited validation or missing some checks | 1.5 – 2.1 |
| **Code Readability & Comments** | 3 | Clean indentation, meaningful names, inline comments present | Minor naming or formatting issues | 1.5 – 2.1 |
| **Overall Structure & Logic** | 3 | Code well-structured, logically organized, fully functional | Logic correct but minor flow or structure issues | 1.5 – 2.1 |

---

## 🗂️ Python Skill Taxonomy Structure

| Skill Category | Sub-Components |
| :--- | :--- |
| **Programming Basics** | Input/Output, Variables & Data Types |
| **Logic & Control Flow** | Operators, Conditional Statements, Loops |
| **Collections** | List, Tuple, Dictionary, Set |
| **Functional Programming** | User-defined Functions, Built-in Functions, Modules |
| **Higher-Order Functions** | Lambda, Map, Filter, Recursion |
| **File Operations** | Open, Close, Read, Write, Update, Remove |
| **Robust Code** | Exception Handling, Assertions |
| **Communication** | Comments, Code Organization, Readability |

---

## ✅ Achievement Criteria & Passing Rules

> **Important Requirements:**
>
> - Students must receive at least **partial (non-zero) credit** in every evaluated section — no component can be left blank or unattempted.
> - To pass, students must **fully achieve at least two major skills**:
>   1. **Data Structures**
>   2. **Function Usage & Modules**
> - Each evaluated assignment must include a **complete feedback report** and a **detailed scorecard** outlining performance across all skill components.
