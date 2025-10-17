courses=[
    {
        "id":2,
        "name":"python"
        
    },
    {
        "id":3,
        "name":"java"

    },
    {
        "id":4,
        "name":"cyber"

    }
]
def get_all_courses():
    return courses
def add_course(course_id, course_name):
    new_course = {
        "id":course_id,
        "name":course_name  
    }
    courses.append(new_course)
    print('Successfully added course')