# Student Grade Management System

**Author:** Fadila Khalifa

**Disclaimer:** Only copy code that is written under `bash`. Do not copy the word `bash` itself.

**Github Repository:** https://github.com/fadila-akhalifa/Student-Grade-Management-System

A Python-based application that enables teachers to **manage student records, enter and process grades, calculate academic results, store and retrieve data and apply software development practices** such as object-oriented programming, testing, version control, documentation, and deployment. It is deployed on the Raspberry Pi.

# Contents
1. System Description
2. Code Breakdown
3. System Usage
4. System Testing
5. Deployment Instructions

## 1. System Description
The system stores each student as an object. Each student has a name, an ID, and a private list of grades. The system stores two kinds of students:

- Undergraduate Student, which has a `major`.
- Graduate Student, which has a `program title`.

Using the input grades, the system is then able to calculate the average and a letter grade for each student. Students can then be sorted by average grade, saved to a text file, and read back from a text file. The classes, functions, objects, unit tests and a demonstration code are placed inside `Student.py`.

### Objectives
-  Use object-oriented programming (OOP): classes, encapsulation, inheritance and method overriding.
- Implement sorting algorithm (bubble sort) to sort students by average grade.
- Save and read data using file handling.
- Test the code using unit tests.
- Push the project to GitHub using git commands.
- Deploy the application on a Raspberry Pi.


### Features
- Two types of students that both inherit from Student (base class).
- Private grades, accessed only through get_grades and add_grades.
- Grade validation: grades must be a number between 0 and 100, invalid grades are rejected.
- Calculates the average grade.
- Calculates the letter grades and displays "N/A" for a student who has no grades.
- Sorts students by average grade starting with the lowest first.
- Saves and reads students from a text file.
- The program can handle a missing file, printing a message instead of the program crashing.
- The program has built-in unit tests and a demonstration code.

### Requirements
- Python 3.8 or later.
- No external python libraries required.
- Git, to clone the repository.
- For Deployment Purposes: Raspberry Pi running Raspberry Pi OS, on the same network as your laptop.

## 2. Code Breakdown
### Repository Structure

|File Name|	File Contents|
|---|---|
|`Student.py`	|Main file contains: classes, functions, objects, sorting method, unit tests and demonstration code|
|`README.md` |	Project Documentation|
|`students.txt`|	Created when records are saved|
|`test_students.txt`|	Created by the unit tests|
| `image.png`| Terminal Output after running the unit tests
### Class Student (base class)

|Function Name|	Function Purpose|
|---|---|
|`__init__(self, name, student_id)`|Creates a student with an empty private grades list.|
|`get_grades()`|Returns a copy of the student's grades so outside code cannot change the private list.
|`add_grades()`|Adds one grade at a time. The grades must be a number between 0 and 100. Boolean and invalid grades are rejected and nothing is stored in the list.
|`calculate_average()`|	Returns the average, or 0 if there are no grades
|`calculate_grade()`|	Returns the letter grade of each student based on their average grade , or if there are no grades it returns "N/A".
 |`display_info()`|	Prints the name, ID, grades, average grade (rounded to 2 decimal places), and letter grade for each student.

Grade scale: **A** 90 and above, **B** 80 to below 90, **C** 70 to below 80, **D** 60 to below 70, **F** below 60.

### Class UndergraduateStudent(Student)
This class inherits from `Student` (base class) and adds the attribute **major**. It overrides the method `display_info()`: it prints a heading, calls `super().display_info()`, then prints the major.

### Class GraduateStudent(Student)
This class inherits from `Student` (base class) and adds the attribute **program_title**. It overrides the method `display_info()`: it prints a heading, calls `super().display_info()`, then prints the program title.

### Function Grades_sort(students)
This function sorts a list of students by their average grade, starting with the lowest, using the bubble sort algorithm. Neighbouring students are compared with `calculate_average()` and swapped when they are in the wrong order. After it is sorted, the list is then returned.

### Function save_students(students, filename)
This function is used to open a file for writing. It writes one line per student. Each line contains the student type, name, ID, major/program title, and the grades separated by a semi-colon (;):

    Undergraduate,Dina,2606,Fashion Design,80;85
    Graduate,Hussien,2607,Graphic Design,92;94

### Function read_students(filename)
This function is used to read the file line by line. It skips blank lines and rebuilds the correct student objects. The grades are added through `add_grades()`. If the file does not exist, the `FileNotFoundError` is caught, a message is printed and the program returns an empty list.

### Class testClass
This class contains five unit tests written using the built-in python unittest module. More details in the System Testing section.

### Demonstration Code
The demonstration code is placed under the `if __name__ == "__main__"` found at the end of `Student.py`. It creates students and displays them, sorts a list of students, saves and reads students from a file, reads a missing file, and runs the unit tests.

## 3. System Usage
### Setup
Install **Python 3** and **Git**.

#### Check that python is available:
    bash
    python3 --version

#### Check that Git is available:
    bash
    git --version

### Installation
    bash
    git clone https://github.com/fadila-akhalifa/Student-Grade-Management-System
    cd Student-Grade-Management-System

### Running the program:
    bash
    python3 Student.py

#### Expected Output:
```
--- Undergraduate Student ---
Name: Fadila
Student ID: 2600
Grades: [96, 88, 78]
Average Grade: 87.33
Letter Grade: B
Major: Electrical Engineering

--- Graduate Student ---
Name: Malika
Student ID: 2601
Grades: [85, 92, 90]
Average Grade: 89.0
Letter Grade: B
Program: Mechanical Engineering
Sorted List
--- Undergraduate Student ---
Name: Sara
Student ID: 2604
Grades: [96, 87, 76]
Average Grade: 86.33
Letter Grade: B
Major: Cybersecurity
--- Undergraduate Student ---
Name: Ahmed
Student ID: 2602
Grades: [80, 93, 88]
Average Grade: 87.0
Letter Grade: B
Major: Computer Science
--- Graduate Student ---
Name: Mohamed
Student ID: 2603
Grades: [90, 92, 96]
Average Grade: 92.67
Letter Grade: A
Program: Software Engineering
Reading saved students
--- Undergraduate Student ---
Name: Dina
Student ID: 2606
Grades: [80.0, 85.0]
Average Grade: 82.5
Letter Grade: B
Major: Fashion Design
--- Graduate Student ---
Name: Hussien
Student ID: 2607
Grades: [92.0, 94.0]
Average Grade: 93.0
Letter Grade: A
Program: Graphic Design
Testing Missing File
Error: the file No_file.txt does not exist
Returned List: []
.Invalid grade: 150 - must be a number between 0 and 100
Invalid grade: -5 - must be a number between 0 and 100
.Error: the file missing_file.txt does not exist
...
----------------------------------------------------------------------
Ran 5 tests in 0.002s

OK
```
Grades read back from the file appear as decimals, for example [80.0, 85.0]. The averages are not affected.

## 4. System Testing
The five test cases are in the class `testClass` inside `Student.py`.

### Run the demonstration and the tests together:
    bash
    python3 Student.py
    
### Run only the tests:
    bash
    python3 -m unittest -v Student

The output should look like this: 
![Terminal Output](image.png)

All tests should end with **OK**. Messages such as `Invalid grade` printed are expected.

### Test Cases

|Requirement|Test|Input|Expected Result|
|---|---|---|---|
|A student with valid grades receives the correct average|	`test_average`|	Grades (80,90,100)|The average is 90.
|Invalid grades are rejected. The grades should always be between 0 and 100	|`test_invalid_grades`|	Grades (150 and -5)	|Nothing is stored and the list remains empty.|
|A student with no grades is handled correctly|	`test_no_grades`|A student with no grades inputted|	The average would be 0 and letter grade would appear as "N/A".|
|A file containing student information is read correctly|	`test_read_file`|	Saves an undergraduate with grades 96 and 88, then reads them back|	The name displayed is "Fadila" and the grades are 96 and 88.|
|A missing file does not crash the program	|`test_missing_file`|A file name that does not exist| An empty list is returned.|


## 5. Deployment Instructions
The application is deployed on a target device. The target device is a Raspberry Pi running Raspberry Pi OS (Linux system). The program is copied to the Pi over the network, and the Pi is controlled remotely using SSH.

**Where to type the commands:** Open a terminal on your laptop (Windows Terminal on Windows, Terminal on macOS or Linux)

### Preconditions
- Your laptop and the Pi are on the same network.
- You know the Pi's IP address, username and password. The default username is pi.
- In the below command's replace `<pi-ip>` with the IP address and `Name123` with your folder name.
- SSH is enabled on the Pi.
- Student.py is in the current folder of your laptop's terminal.

### Step 1: Check that the laptop can reach the Pi:
    bash
    ping <pi-ip>
    
### Step 2: Copy the program to the Pi:
    bash
    scp Student.py pi@<pi-ip>:/home/pi/Desktop/

A fingerprint question would appear answer yes, then type the Pi's password (nothing appears while typing the password)

### Step 3: Log in to the Pi:
    bash
    ssh pi@<pi-ip>

You are now logged into the Pi. Every command now runs on the Pi not the laptop.

### Step 4: Make sure Python is installed on the Pi:
    bash
    python3 --version

If the command is not found, install Python 3:

    bash
    sudo apt update
    sudo apt install python3

### Step 5: Create a project folder and move the file into it:
    bash
    cd Desktop
    mkdir Name123
    mv Student.py Name123
    cd Name123
    ls
After running `ls` in the terminal, `Student.py` should appear.

### Step 6: Run the unit tests:
    bash
    python3 -m unittest -v Student

### Step 7: Run the program:
    bash
    python3 Student.py 

**Expected Result:** The demonstration output followed by the unit tests ending with OK.

### Step 8: Verify the results:
    bash
    cat students.txt
    exit
`students.txt `should list the saved students records.

`exit` makes you leave the Pi.


