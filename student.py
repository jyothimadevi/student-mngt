students= [
    {
         "id": 1,
         "name":"jyothi",
         "course":1,
         "marks": {
             "s1":70,
             "s2":65,
             "s3":55,
             "s4":80,
             "s5":75,
             "s6":88,
             "s7":89,
             "s8":95
         }, 
        "attendance":{
             "s1":83.5,
             "s2":77,
             "s3":67.2,
             "s4":87,
             "s5":66.5,
             "s6":87,
             "s7":87,
             "s8":85
        
        }
    }
]

def get_all_students():
    return students


def add_student(student_id, student_name, course_id):
    new_student = {
         "id": student_id,
         "name":student_name,
         "course":course_id,
         "marks": {
             "s1":0,
             "s2":0,
             "s3":0,
             "s4":0,
             "s5":0,
             "s6":0,
             "s7":0,
             "s8":0
         }, 
        "attendance":{
             "s1":0,
             "s2":0,
            "s3":0,
             "s4":0,
            "s5":0,
             "s6":0,
            "s7":0,
            "s8":0     
        }
    }
    students.append(new_student)
    print('Successfully added student')