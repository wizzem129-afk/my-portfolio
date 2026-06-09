from app import app, db, Course

def add_first_course():
    with app.app_context():
        # Define your first course here
        my_course = Course(
            title="Introduction to Computer Science",
            module="CS100",
            progress=0
        )
        db.session.add(my_course)
        db.session.commit()
        print("✅ First course loaded into the database!")

if __name__ == '__main__':
    add_first_course()