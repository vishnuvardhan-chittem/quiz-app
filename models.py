from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class Topic(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(50), unique=True, nullable=False)
    questions = db.relationship('Question', backref='topic_ref', lazy=True, cascade="all, delete-orphan")

class Question(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    topic_id = db.Column(db.Integer, db.ForeignKey('topic.id'), nullable=False)
    q_text = db.Column(db.String(500), nullable=False)
    op1 = db.Column(db.String(200), nullable=False)
    op2 = db.Column(db.String(200), nullable=False)
    op3 = db.Column(db.String(200), nullable=False)
    op4 = db.Column(db.String(200), nullable=False)
    correct_ans = db.Column(db.String(200), nullable=False)