

from student import get_all_students, add_student
from courses import get_all_courses,add_course


def main():
    while True:
        print('''
                1. View Students
                2. View Courses
                3. Add Student
                4. add course
            ''')
        choice = input('Enter choice:')

        if choice == '1':
            students = get_all_students()
            print(students)
        elif choice == '2':
            courses = get_all_courses()
            print(courses) 
        elif choice == '3':
            student_id = input('Enter ID:')
            student_name = input('Enter Name:')
            course_id = input('Enter course id:') 
            add_student(student_id, student_name, course_id)
        elif choice=='4':
            course_id=input('enter id:')
            course_name=input('enter name:')
            add_course(course_id,course_name)



if __name__ == '__main__':
    main()