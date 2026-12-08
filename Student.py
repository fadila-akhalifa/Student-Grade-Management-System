import unittest

class Student:
    def __init__(self, name, student_id):
        self.name = name
        self.student_id = student_id
        self.__grades = []

    def get_grades(self):
        return self.__grades.copy()

    def add_grades(self, grade):
        if isinstance(grade, (int, float)) and not isinstance(grade, bool) and 0 <= grade <= 100:
            self.__grades.append(grade)
        else:
            print("Invalid grade:" ,grade,"- must be a number between 0 and 100")

    def calculate_average(self):
        if len(self.__grades) == 0:
            return 0
        return sum(self.__grades) / len(self.__grades)

    def calculate_grade(self):
        if len(self.__grades) == 0:
            return "N/A"
        average = self.calculate_average()
        if average >= 90:
            return "A"
        elif average >= 80:
            return "B"
        elif average >= 70:
            return "C"
        elif average >= 60:
            return "D"
        else:
            return "F"

    def display_info(self):
        print(f"Name: {self.name}")
        print(f"Student ID: {self.student_id}")
        print(f"Grades: {self.get_grades()}")
        print("Average Grade:", round(self.calculate_average(),2))
        print(f"Letter Grade: {self.calculate_grade()}")

class UndergraduateStudent(Student):
    def __init__(self,name,student_id ,major):
      super().__init__(name, student_id )
      self.major = major

    def display_info(self):
      print("--- Undergraduate Student ---")
      super().display_info()
      print(f"Major: {self.major}")

class GraduateStudent(Student):
    def __init__(self,name, student_id, program_title):
      super().__init__(name , student_id)
      self.program_title = program_title
  
    def display_info(self):
      print("--- Graduate Student ---")
      super().display_info()
      print(f"Program: {self.program_title}")

def Grades_sort (students):
    n = len(students)
    for i in range (n-1):
        for j in range (n-1-i):
            if students[j].calculate_average() > students[j+1].calculate_average():
                students[j] , students[j+1] = students[j+1] , students[j]
    return students

def save_students(students, filename):
    file = open(filename , "w")
    for s in students:
        if isinstance(s , GraduateStudent):
            kind,extra= "Graduate",s.program_title
        elif isinstance(s,UndergraduateStudent):
            kind, extra= "Undergraduate",s.major
        else:
            kind,extra ="Student",""
        grades =";".join(str(g)for g in s.get_grades())
        file.write(kind+","+s.name+","+str(s.student_id)+","+extra+","+grades+"\n")
    file.close()

def read_students(filename):
    students=[]
    try:
        file = open(filename,"r")
        for line in file:
            line=line.strip()
            if line =="":
                continue
            kind,name,student_id,extra,grades=line.split(",")
            if kind == "Graduate":
                s = GraduateStudent(name,student_id,extra)
            elif kind == "Undergraduate":
                s = UndergraduateStudent(name,student_id,extra)
            else:
                s = Student(name, student_id)
            if grades !="":
                for g in grades.split(";"):
                    s.add_grades(float(g))
            students.append(s)
        file.close()
    except FileNotFoundError:
        print("Error: the file", filename , "does not exist")
    return students

class testClass(unittest.TestCase):
   def test_average(self):
         s = Student("Malika" , "2602")
         s.add_grades(80)
         s.add_grades(90)
         s.add_grades(100)
         self.assertEqual(s.calculate_average() , 90)

   def test_invalid_grades(self):
         s = Student("Malika" , "2602")
         s.add_grades(150)
         s.add_grades(-5)
         self.assertEqual(s.get_grades() , [])
  
   def test_no_grades(self):
         s = Student("Malika" , "2602")
         self.assertEqual(s.calculate_average() , 0)
         self.assertEqual(s.calculate_grade(), "N/A")
  
   def test_read_file(self):
        u = UndergraduateStudent("Fadila" , "2600" , "Electrical Engineering")
        u.add_grades(96)
        u.add_grades(88)
        save_students([u] , "test_students.txt")
        students = read_students("test_students.txt")
        self.assertEqual(students[0].name , "Fadila")
        self.assertEqual(students[0].get_grades() , [96,88])
   
   def test_missing_file(self):
        self.assertEqual(read_students("missing_file.txt"), [])


if __name__ == "__main__":
    Student1 = UndergraduateStudent("Fadila" , "2600" , "Electrical Engineering")
    Student2 = GraduateStudent("Malika" , "2601" , "Mechanical Engineering")

    Student1.add_grades(96)
    Student1.add_grades(88)
    Student1.add_grades(78)

    Student2.add_grades(85)
    Student2.add_grades(92)
    Student2.add_grades(90)

    Student1.display_info()

    print()

    Student2.display_info()

    Undergrad1 = UndergraduateStudent("Ahmed","2602","Computer Science")
    for g in [80,93,88]:
        Undergrad1.add_grades(g)

    grad1 = GraduateStudent("Mohamed" , "2603" , "Software Engineering")
    for g in [90,92,96]:
        grad1.add_grades(g)

    Undergrad2 = UndergraduateStudent("Sara", "2604" , "Cybersecurity")
    for g in [96,87,76]:
        Undergrad2.add_grades(g)

    student_list = [Undergrad1,grad1,Undergrad2]
    sorted_students = Grades_sort(student_list)

    print("Sorted List")
    for s in sorted_students:
        s.display_info()

    S1 = UndergraduateStudent("Dina","2606","Fashion Design")
    S1.add_grades(80)
    S1.add_grades(85)

    S2 = GraduateStudent("Hussien", "2607","Graphic Design")
    S2.add_grades(92)
    S2.add_grades(94)

    save_students([S1,S2] , "students.txt")

    print("Reading saved students")
    loaded_students=read_students("students.txt")
    for s in loaded_students:
        s.display_info()

    print("Testing Missing File")
    missing =read_students("No_file.txt")
    print("Returned List:" , missing)

    unittest.main()

   
       
    


