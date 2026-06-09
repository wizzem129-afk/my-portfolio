from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__)
app.secret_key = "ultimate_secret_2026"

# This dictionary stores our quizzes
# This dictionary now has 3 quizzes: Python, HTML/CSS, and JavaScript
QUIZ_DATA = {
    'python-basics': {
        'title': 'Python Basics Quiz',
        'questions': [
            {'q': 'What is the correct extension for Python files?', 'options': ['.py', '.pt', '.pyt'], 'a': '.py'},
            {'q': 'How do you output "Hello World" in Python?', 'options': ['echo("Hello World")', 'print("Hello World")', 'p("Hello World")'], 'a': 'print("Hello World")'},
            {'q': 'Which one is NOT a legal variable name?', 'options': ['my_var', 'my-var', '_myvar'], 'a': 'my-var'}
        ]
    },
    'html-css': {
        'title': 'HTML & CSS Mastery',
        'questions': [
            {'q': 'What does HTML stand for?', 'options': ['Hyper Text Markup Language', 'High Tech Modern Language', 'Hyperlink Text Management'], 'a': 'Hyper Text Markup Language'},
            {'q': 'Which property changes text color?', 'options': ['font-style', 'text-color', 'color'], 'a': 'color'}
        ]
    },
    'javascript': {
        'title': 'JavaScript Basics',
        'questions': [
            {'q': 'Inside which HTML element do we put JavaScript?', 'options': ['<js>', '<script>', '<javascript>'], 'a': '<script>'}
        ]
    }
}

@app.route('/')
def dashboard():
    if not session.get('logged_in'):
        return redirect(url_for('login_page'))
    return render_template('index.html')

@app.route('/login', methods=['GET', 'POST'])
def login_page():
    error = None
    if request.method == 'POST':
        if request.form.get('username') == 'admin' and request.form.get('password') == '1234':
            session['logged_in'] = True
            return redirect(url_for('dashboard'))
        error = "Login failed."
    return render_template('login.html', error=error)

@app.route('/quizzes')
def quizzes_page():
    if not session.get('logged_in'):
        return redirect(url_for('login_page'))
    return render_template('quizzes.html')

@app.route('/quiz/<quiz_id>')
def start_quiz(quiz_id):
    if not session.get('logged_in'):
        return redirect(url_for('login_page'))
    
    # This pulls the data (Python, HTML, or JS) from your QUIZ_DATA dictionary
    quiz = QUIZ_DATA.get(quiz_id)
    
    if quiz:
        # This MUST match the filename in your templates folder
        return render_template('quiz_run.html', quiz=quiz)
    
    return "Quiz not found", 404

@app.route('/courses')
def courses_page():
    if not session.get('logged_in'):
        return redirect(url_for('login_page'))
    
    videos = [
        # Python Section
        {'title': '1. Python for Beginners (Full Course)', 'id': '_uQrJ0TkZlc'},
        {'title': '2. Python Object Oriented Programming', 'id': 'ZDa-Z5JzLYM'},
        {'title': '3. Automating Tasks with Python', 'id': 'vEQ8CXFWNQY'},
        
        # Web Development (HTML/CSS)
        {'title': '4. HTML & CSS Full Course - 6 Hours', 'id': 'mU6an7qMCdg'},
        {'title': '5. Modern Flexbox & Grid Layouts', 'id': '3YW65K2mreM'},
        {'title': '6. Responsive Web Design 2026', 'id': 'srvUrASNj0s'},
        
        # JavaScript & Logic
        {'title': '7. JavaScript Mastery in 60 Minutes', 'id': 'W6NZfCO5SIk'},
        {'title': '8. Modern JS ES6+ Features', 'id': 'nZ1DMMsyVyI'},
        
        # Flask & Backend
        {'title': '9. Flask Web App Tutorial', 'id': 'dam0G9ad6KA'},
        {'title': '10. Working with SQL Databases', 'id': 'HXV3zeQKqGY'},
        
        # Data Science & AI (Bonus)
        {'title': '11. Data Analysis with Pandas', 'id': 'vmEHCJofslg'},
        {'title': '12. Intro to Machine Learning', 'id': 'i_LwzRVP7bg'}
    ]
    return render_template('courses.html', videos=videos)
@app.route('/logout')
def logout():
    session.pop('logged_in', None)  # This "forgets" the user is logged in
    return redirect(url_for('login_page'))
if __name__ == '__main__':
    app.run(debug=True, port=5002)