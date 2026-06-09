from app import app, db, Quiz

def populate_quiz():
    with app.app_context():
        # Clear old quizzes
        Quiz.query.delete()
        
        # Add new questions
        q1 = Quiz(title="Database Fundamentals", score="10 Pts")
        q2 = Quiz(title="Network Infrastructure", score="10 Pts")
        
        db.session.add_all([q1, q2])
        db.session.commit()
        print("✅ Quizzes loaded successfully!")

if __name__ == '__main__':
    populate_quiz()