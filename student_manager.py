
from database import get_connection

class Student_Manager:

    def display_students(self, students):
        
        for student in students:
            
            print("-" * 40)
            print("ID         :", student[0])
            print("Name       :", student[1])
            print("Age        :", student[2])
            print("Department :", student[3])
            print("Attendance :", student[4])
            print("GPA        :", student[5])
            print("-" * 40)
    
    
    def add_student(self,name,age,department,attendance,gpa):

        conn=get_connection()
        cursor=conn.cursor()


        query=" insert into students (name,age,department,attendance,gpa) values (%s,%s,%s,%s,%s)"

        values=(name,age,department,attendance,gpa)

        cursor.execute(query,values)

        conn.commit()
        cursor.close()
        conn.close()

        print("STUDENT ADDED")

    
    def view_students(self):
        
        conn = get_connection()
        cursor = conn.cursor()
        
        cursor.execute("SELECT * FROM students")
        students = cursor.fetchall()
        self.display_students(students)
        
        cursor.close()
        conn.close()

    def search_student(self, student_id):
        
        conn = get_connection()
        cursor = conn.cursor()
        
        cursor.execute("SELECT * FROM students WHERE id=%s",(student_id,))
        student = cursor.fetchone()

        self.display_students([student])
        cursor.close()
        conn.close()

        
    def update_gpa(self, student_id, new_gpa):
        
        conn = get_connection()
        cursor = conn.cursor()
        
        cursor.execute("UPDATE students SET gpa=%s WHERE id=%s",(new_gpa, student_id))
        
        conn.commit()
        cursor.close()
        conn.close()

    
    def delete_student(self, student_id):
        
        conn = get_connection()
        cursor = conn.cursor()
        
        cursor.execute("DELETE FROM students WHERE id=%s",(student_id,))
        
        conn.commit()
        cursor.close()
        conn.close()


    def search_by_name(self, name):
        
        conn = get_connection()
        cursor = conn.cursor()
        
        cursor.execute("SELECT * FROM students WHERE name LIKE %s",(f"%{name}%",))
        
        students = cursor.fetchall()
        self.display_students(students)
        
        cursor.close()
        conn.close()

    
    def update_attendance(self, student_id, attendance):
        
        conn = get_connection()
        cursor = conn.cursor()
        
        query = "UPDATE students SET attendance=%s WHERE id=%s"
        
        cursor.execute(query, (attendance, student_id))
        
        conn.commit()
        print("Attendance Updated")
        
        cursor.close()
        conn.close()
    
    
    def sort_by_gpa(self):
        
        conn = get_connection()
        cursor = conn.cursor()
        
        query = "SELECT * FROM students ORDER BY gpa DESC"
        
        cursor.execute(query)
        students = cursor.fetchall()
        
        for student in students:
            print(student)
            
            
        cursor.close()
        conn.close()


    def top_performer(self):
        
        conn = get_connection()
        cursor = conn.cursor()
        
        query = "SELECT * FROM students ORDER BY gpa DESC LIMIT 1"
        
        cursor.execute(query)
        student = cursor.fetchone()
        print(student)
        
        cursor.close()
        conn.close()

    def average_gpa(self):
        
        conn = get_connection()
        cursor = conn.cursor()
        
        query = "SELECT AVG(gpa) FROM students"
        
        cursor.execute(query)
        avg = cursor.fetchone()
        print("Average GPA:", round(avg[0], 2))
        
        cursor.close()
        conn.close()

    
    def student_ranking(self):
        
        conn = get_connection()
        cursor = conn.cursor()
        
        
        query = "SELECT name, gpa FROM students ORDER BY gpa DESC"
        cursor.execute(query)
        students = cursor.fetchall()
        
       
        print("\nRank\tName\tGPA")
        rank = 1
        for name, gpa in students:
            print(rank, name, gpa)
            rank += 1
        
        cursor.close()
        conn.close()