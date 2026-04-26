from flask import Flask, render_template, request, redirect, session
import json
import os

app = Flask(__name__)
app.secret_key = "quiz"
DATA_FOLDER = "quiz_data"  # Folder for separate files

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




# ---------- LOAD / SAVE ----------



# ---------- DEFAULT QUESTIONS ----------

questions = {

    "python": [
        {"q": "What is Python?", "options": ["Language", "Snake", "Car", "Food"], "ans": "Language"},
        {"q": "Keyword for function?", "options": ["def", "fun", "define", "func"], "ans": "def"},
        {"q": "Print function?", "options": ["echo", "print()", "write()", "show()"], "ans": "print()"},
        {"q": "List symbol?", "options": ["{}", "[]", "()", "<>"], "ans": "[]"},
        {"q": "Comment symbol?", "options": ["//", "#", "/* */", "<!--"], "ans": "#"},
        {"q": "Input function?", "options": ["scan()", "input()", "read()", "get()"], "ans": "input()"},
        {"q": "Loop keyword?", "options": ["repeat", "for", "loop", "iterate"], "ans": "for"},
        {"q": "String quotes?", "options": ["''", "\"\"", "Both", "None"], "ans": "Both"},
        {"q": "File open function?", "options": ["open()", "file()", "read()", "get()"], "ans": "open()"},
        {"q": "Exit program?", "options": ["stop", "end", "exit()", "finish"], "ans": "exit()"}
    ],

    "html": [
        {"q": "HTML stands for?", "options": ["Markup Language", "Style Sheet", "Programming", "Code"], "ans": "Markup Language"},
        {"q": "HTML tag symbols?", "options": ["<>", "{>", "[]", "()"], "ans": "<>"},
        {"q": "Paragraph tag?", "options": ["<p>", "<h1>", "<div>", "<span>"], "ans": "<p>"},
        {"q": "Link tag?", "options": ["<a>", "<link>", "<href>", "<url>"], "ans": "<a>"},
        {"q": "Image tag?", "options": ["<img>", "<pic>", "<image>", "<src>"], "ans": "<img>"},
        {"q": "Line break tag?", "options": ["<br>", "<lb>", "<break>", "<line>"], "ans": "<br>"},
        {"q": "Heading tag?", "options": ["<h1>", "<head>", "<title>", "<top>"], "ans": "<h1>"},
        {"q": "Table tag?", "options": ["<table>", "<tab>", "<tr>", "<td>"], "ans": "<table>"},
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

# ---------- LOGIN ----------

# Simple user database (add more users as needed)
users = {
    "admin": "password123",
    "user": "quiz123",
    "student": "test"
}

@app.route('/')
def login():
    return render_template('login.html')

# ---------- HOME ----------

@app.route('/home', methods=['POST'])
def home():
    name = request.form['name']
    password = request.form['password']
    
    # Validate credentials
    if name in users and users[name] == password:
        session['name'] = name
        return render_template('home.html', name=name)
    else:
        return render_template('login.html', error="Invalid name or password")

# ---------- TOPICS ----------

@app.route('/topics')
def topics():
    default_topics = list(questions.keys())
    created_topics = get_all_topics()
    all_topics = list(set(default_topics + created_topics))
    return render_template('topics.html', topics=all_topics)

# ---------- CREATE QUIZ ----------

@app.route('/create', methods=["GET", "POST"])
def create():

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
    topic = topic.lower()
    default_q = questions.get(topic, [])
    created_q = load_topic(topic)
    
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
    score = int(request.form.get('score', 0))
    name = session.get('name', 'Guest')
    return render_template('result.html', score=score, total=10, name=name)
@app.route('/logout')
def logout():
    session.clear()   # 🔥 clears login data
    return redirect('/')

# ---------- RUN ----------

if __name__ == '__main__':
    app.run(debug=True)