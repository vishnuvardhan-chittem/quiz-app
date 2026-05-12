from flask import Flask, render_template, request, redirect, session
import json
import os
from datetime import datetime

app = Flask(__name__)
app.secret_key = "quiz"
DATA_FOLDER = "quiz_data"  # Folder for separate files
LEADERBOARD_FILE = "leaderboard.json"

# Create folder automatically
if not os.path.exists(DATA_FOLDER):
    os.makedirs(DATA_FOLDER)

# ---------- NEW FUNCTIONS (Separate Files) ----------

def load_topic(topic):
    """Load questions from separate file for each topic"""
    filepath = os.path.join(DATA_FOLDER, f"{topic}.json")
    if os.path.exists(filepath):
        with open(filepath, "r", encoding="utf-8-sig") as f:
            return json.load(f)
    return []

def save_topic(topic, data):
    """Save questions to separate file"""
    filepath = os.path.join(DATA_FOLDER, f"{topic}.json")
    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)
def get_all_topics():
    """Get all created topic files"""
    topics = []
    if os.path.exists(DATA_FOLDER):
        for file in os.listdir(DATA_FOLDER):
            if file.endswith(".json"):
                topics.append(file.replace(".json", ""))
    return topics


def load_leaderboard():
    if os.path.exists(LEADERBOARD_FILE):
        with open(LEADERBOARD_FILE, "r", encoding="utf-8-sig") as f:
            return json.load(f)
    return []


def save_leaderboard(data):
    with open(LEADERBOARD_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)


def append_leaderboard_record(name, topic, score, total):
    board = load_leaderboard()
    board.append({
        "name": name,
        "topic": topic,
        "score": score,
        "total": total,
        "timestamp": datetime.now().isoformat()
    })
    board.sort(key=lambda item: (-item.get("score", 0), item.get("timestamp", "")))
    save_leaderboard(board)
    return board


# ---------- USER MANAGEMENT ----------

USERS_FILE = "users.json"

def load_users():
    """Load all registered users from users.json"""
    if os.path.exists(USERS_FILE):
        with open(USERS_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return []


def save_users(users_data):
    """Save users to users.json"""
    with open(USERS_FILE, "w", encoding="utf-8") as f:
        json.dump(users_data, f, indent=4)


def user_exists(username):
    """Check if username already exists"""
    users_data = load_users()
    return any(u["username"] == username for u in users_data)


def authenticate_user(username, password):
    """Authenticate user and return user data if valid"""
    users_data = load_users()
    for user in users_data:
        if user["username"] == username and user["password"] == password:
            return user
    return None


def is_admin():
    """Check if current user is admin"""
    return session.get("role") == "admin"



# ---------- LOAD / SAVE ----------



# ---------- DEFAULT QUESTIONS ----------

questions = {
    "python": [
        {"q": "What is Python?", "options": ["Programming Language", "Snake", "Library", "Framework"], "ans": "Programming Language"},
        {"q": "Which symbol is used for comments in Python?", "options": ["//", "#", "/*", "--"], "ans": "#"},
        {"q": "What is the correct way to create a list in Python?", "options": ["list = [1, 2, 3]", "list = (1, 2, 3)", "list = {1, 2, 3}", "list = <1, 2, 3>"], "ans": "list = [1, 2, 3]"},
        {"q": "How do you create a function in Python?", "options": ["function myFunc()", "def myFunc():", "func myFunc()", "define myFunc()"], "ans": "def myFunc():"},
        {"q": "Which keyword is used for loop in Python?", "options": ["for", "while", "loop", "foreach"], "ans": "for"},
        {"q": "What is the output of len('Python')?", "options": ["5", "6", "7", "Error"], "ans": "6"},
        {"q": "Which data type is immutable in Python?", "options": ["List", "Dictionary", "Tuple", "Set"], "ans": "Tuple"},
        {"q": "What does == do in Python?", "options": ["Assignment", "Comparison", "Concatenation", "Increment"], "ans": "Comparison"},
        {"q": "How do you import a module in Python?", "options": ["include module", "import module", "load module", "use module"], "ans": "import module"},
        {"q": "What is the correct syntax for inheritance in Python?", "options": ["class Child < Parent:", "class Child(Parent):", "class Child : Parent", "class Child -> Parent:"], "ans": "class Child(Parent):"}
    ],

    "java": [
        {"q": "Java is primarily used for?", "options": ["Web Development", "Desktop Applications", "Mobile Apps & Enterprise", "Game Development"], "ans": "Mobile Apps & Enterprise"},
        {"q": "What is the entry point of a Java program?", "options": ["start()", "main()", "run()", "init()"], "ans": "main()"},
        {"q": "Which keyword is used to create a class in Java?", "options": ["class", "Class", "CLASS", "clazz"], "ans": "class"},
        {"q": "What is the correct syntax for a Java method?", "options": ["void method()", "public void method() {}", "public void method():", "method() {}"], "ans": "public void method() {}"},
        {"q": "What does OOP stand for?", "options": ["Object Oriented Programming", "Object Operated Process", "Output Oriented Program", "None"], "ans": "Object Oriented Programming"},
        {"q": "Which of the following is NOT a primitive data type in Java?", "options": ["int", "boolean", "String", "double"], "ans": "String"},
        {"q": "How do you declare a constant in Java?", "options": ["const", "static", "final", "immutable"], "ans": "final"},
        {"q": "What is the default value of an integer in Java?", "options": ["1", "0", "null", "undefined"], "ans": "0"},
        {"q": "Which keyword is used for inheritance in Java?", "options": ["extends", "implements", "inherit", "extends implements"], "ans": "extends"},
        {"q": "What is an interface in Java?", "options": ["A class", "A blueprint for methods", "A variable", "A loop"], "ans": "A blueprint for methods"}
    ],

    "html": [
        {"q": "HTML stands for?", "options": ["Markup Language", "Style Sheet", "Programming", "Code"], "ans": "Markup Language"},
        {"q": "HTML tag symbols?", "options": ["[]", "{>", "<>", "()"], "ans": "<>"},
        {"q": "Paragraph tag?", "options": ["<div>", "<h1>", "<p>", "<span>"], "ans": "<p>"},
        {"q": "Link tag?", "options": ["<url>", "<link>", "<href>", "<a>"], "ans": "<a>"},
        {"q": "Image tag?", "options": ["<pic>", "<img>", "<image>", "<src>"], "ans": "<img>"},
        {"q": "Line break tag?", "options": ["<break>", "<lb>", "<br>", "<line>"], "ans": "<br>"},
        {"q": "Heading tag?", "options": ["<top>", "<head>", "<title>", "<h1>"], "ans": "<h1>"},
        {"q": "Table tag?", "options": ["<tr>", "<tab>", "<table>", "<td>"], "ans": "<table>"},
        {"q": "Form tag?", "options": ["<form>", "<input>", "<data>", "<enter>"], "ans": "<form>"},
        {"q": "List tags?", "options": ["<ul>", "<ol>", "Both", "None"], "ans": "Both"}
    ],

    "css": [
        {"q": "CSS stands for?", "options": ["Cascading Style Sheets", "Computer Style", "Creative Style", "Color Sheet"], "ans": "Cascading Style Sheets"},
        {"q": "Color property?", "options": ["color", "bg", "font", "paint"], "ans": "color"},
        {"q": "Background property?", "options": ["bgcolor", "background", "color", "back"], "ans": "background"},
        {"q": "Font size property?", "options": ["font-size", "text-size", "size", "font"], "ans": "font-size"},
        {"q": "Class selector?", "options": [".", "#", "*", "&"], "ans": "."},
        {"q": "ID selector?", "options": ["#", ".", "*", "&"], "ans": "#"},
        {"q": "Margin property?", "options": ["margin", "space", "gap", "pad"], "ans": "margin"},
        {"q": "Padding property?", "options": ["padding", "space", "gap", "pad"], "ans": "padding"},
        {"q": "Border property?", "options": ["border", "line", "edge", "frame"], "ans": "border"},
        {"q": "Display property?", "options": ["display", "show", "view", "screen"], "ans": "display"}
    ]
}

# ---------- LOGIN / REGISTRATION ----------

@app.route('/')
def login():
    return render_template('login.html')


@app.route('/register', methods=['GET', 'POST'])
def register():
    """Handle user registration"""
    if request.method == 'POST':
        username = request.form.get('username', '').strip()
        password = request.form.get('password', '').strip()
        confirm_password = request.form.get('confirm_password', '').strip()
        role = request.form.get('role', 'user')
        
        # Validation
        if not username or not password or not confirm_password:
            return render_template('register.html', error="All fields are required")
        
        if len(username) < 3:
            return render_template('register.html', error="Username must be at least 3 characters long")
        
        if len(password) < 6:
            return render_template('register.html', error="Password must be at least 6 characters long")
        
        if password != confirm_password:
            return render_template('register.html', error="Passwords do not match")
        
        if user_exists(username):
            return render_template('register.html', error="Username already exists. Please choose another")
        
        # Add new user
        users_data = load_users()
        users_data.append({
            "username": username,
            "password": password,
            "role": role
        })
        save_users(users_data)
        
        return render_template('register.html', success="Registration successful! You can now login.")
    
    return render_template('register.html')

# ---------- HOME ----------

@app.route('/home', methods=['GET', 'POST'])
def home():
    if request.method == 'POST':
        username = request.form.get('name', '').strip()
        password = request.form.get('password', '').strip()
        
        # Authenticate user
        user = authenticate_user(username, password)
        if user:
            session['name'] = user['username']
            session['role'] = user['role']
            return render_template('home.html', name=session['name'], is_admin=is_admin())
        return render_template('login.html', error="Invalid username or password")

    if "name" in session:
        return render_template('home.html', name=session['name'], is_admin=is_admin())

    return redirect("/")

# ---------- TOPICS ----------

@app.route('/topics')
def topics():
    if "name" not in session:
        return redirect("/")

    default_topics = list(questions.keys())
    created_topics = get_all_topics()
    all_topics = list(set(default_topics + created_topics))
    # Sort to show python first
    all_topics.sort(key=lambda x: x != "python")
    return render_template('topics.html', topics=all_topics, is_admin=is_admin())

# ---------- CREATE QUIZ ----------

@app.route('/create', methods=["GET", "POST"])
def create():
    if "name" not in session or not is_admin():
        return redirect('/home')

    # FIRST TIME OPEN
    if "questions" not in session:
        session["questions"] = []

    if request.method == "POST":

        topic = request.form["topic"].lower()
        question = request.form["question"]
        op1 = request.form.get("op1")
        op2 = request.form.get("op2")
        op3 = request.form.get("op3")
        op4 = request.form.get("op4")
        ans = request.form.get("answer")
        
        # Convert "op1", "op2", etc. to actual answer text
        answer_map = {"op1": op1, "op2": op2, "op3": op3, "op4": op4}
        correct_answer = answer_map.get(ans, ans)

        # SAVE TOPIC IN SESSION
        session["topic"] = topic.lower()

        # ADD QUESTION TO SESSION
        session["questions"].append({
            "q": question,
            "options": [op1, op2, op3, op4],
            "ans": correct_answer
        })

        # ...existing code...

        # SAVE WHEN USER CLICKS "SAVE QUIZ" BUTTON
        if request.form.get("save_quiz") or request.args.get("save"):
            topic = session["topic"]
            
            # Load existing + add new → SAVE TO SEPARATE FILE
            existing = load_topic(topic)
            existing.extend(session["questions"])
            save_topic(topic, existing)
            
            session.pop("questions", None)
            session.pop("topic", None)
            session.modified = True
            return redirect("/topics")

        # IF 10 QUESTIONS → AUTO SAVE (optional)
        if len(session["questions"]) == 10:
            topic = session["topic"]
            existing = load_topic(topic)
            existing.extend(session["questions"])
            save_topic(topic, existing)
            
            session.pop("questions", None)
            session.pop("topic", None)
            session.modified = True
            return redirect("/topics")

        return render_template("create.html", msg=f"{len(session['questions'])} Questions Added")

    return render_template("create.html")

# ---------- QUIZ ----------

@app.route("/quiz/<topic>")
def quiz(topic):
    # Check if user is logged in
    if "name" not in session:
        return redirect("/")
    
    topic = topic.lower()
    default_q = questions.get(topic, [])
    created_q = load_topic(topic)
    
    print(f"Topic: {topic}")
    print(f"Default questions: {len(default_q)}")
    print(f"Created questions: {len(created_q)}")
    
    # Convert old "op1" format to actual answer text
    for q in created_q:
        if q.get("ans", "").startswith("op"):
            options = q.get("options", [])
            ans = q.get("ans", "")
            if ans == "op1" and len(options) > 0:
                q["ans"] = options[0]
            elif ans == "op2" and len(options) > 1:
                q["ans"] = options[1]
            elif ans == "op3" and len(options) > 2:
                q["ans"] = options[2]
            elif ans == "op4" and len(options) > 3:
                q["ans"] = options[3]
    
    # Save converted data back to file
    if any(q.get("ans", "").startswith("op") for q in created_q):
        save_topic(topic, created_q)
    
    # Filter out invalid questions (missing options or null values)
    created_q = [q for q in created_q if q.get("options") and all(opt and opt != "null" for opt in q.get("options", []))]
    
    data = default_q + created_q
    return render_template("quiz.html", data=data, topic=topic)

# ---------- RESULT ----------

@app.route('/result', methods=['POST'])
def result():
    if "name" not in session:
        return redirect("/")

    score = int(request.form.get('score', 0))
    total = int(request.form.get('total', 0))
    topic = request.form.get('topic', 'General')
    name = session.get('name', 'Guest')

    append_leaderboard_record(name, topic, score, total)
    return render_template('result.html', score=score, total=total, name=name, topic=topic)


@app.route('/leaderboard')
def leaderboard():
    if "name" not in session:
        return redirect("/")

    board = load_leaderboard()
    return render_template('leaderboard.html', board=board, name=session['name'])


@app.route('/logout')
def logout():
    session.clear()   # 🔥 clears login data
    return redirect('/')


@app.route("/delete_topic/<topic>", methods=["POST"])
def delete_topic(topic):
    if "name" not in session or not is_admin():
        return redirect('/home')

    topic = topic.lower()
    filepath = os.path.join(DATA_FOLDER, f"{topic}.json")

    # Delete file if exists
    if os.path.exists(filepath):
        os.remove(filepath)

    return redirect("/topics")

# ---------- RUN ----------

if __name__ == '__main__':
    app.run(debug=True)