from app import app, db, Course

def import_my_courses(course_list):
    with app.app_context():
        for item in course_list:
            new_c = Course(title=item['title'], module=item['mod'], progress=0)
            db.session.add(new_c)
        db.session.commit()
        print(f"Successfully imported {len(course_list)} courses!")

# Replace this list with your actual course data!
my_data = [
    {'title': 'Data Structures', 'mod': 'CS101'},
    {'title': 'Operating Systems', 'mod': 'CS202'},
    {'title': 'Web Architecture', 'mod': 'CS305'}
]

if __name__ == '__main__':
    import_my_courses(my_data)