# 🎯 QuizTime - Professional Quiz Application

A modern, professional web-based quiz application built with Flask. Features include admin quiz creation, user quiz participation, real-time leaderboards, and beautiful animations.

## ✨ Features

### 👥 User Features
- **Take Quizzes**: Participate in multiple quizzes across different topics
- **Multiple Attempts**: Users can take quizzes multiple times to improve their scores
- **Real-time Scoring**: Instant feedback after each quiz completion
- **Leaderboard**: View global rankings and compare your performance with other users
- **Personal Statistics**: Track your quiz history and average scores
- **Responsive Design**: Works seamlessly on desktop and mobile devices

### 🔐 Admin Features
- **Create Custom Quizzes**: Build unlimited custom quizzes with multiple questions
- **Quiz Management**: View, edit, and delete custom quizzes
- **Admin Dashboard**: Dedicated admin panel with quick access to quiz management
- **Leaderboard Monitoring**: Track all user performances across the platform

### 🎨 Design Features
- **Professional UI**: Modern, clean, and intuitive interface
- **Smooth Animations**: Delightful transitions and hover effects
- **Color-Coded Leaderboard**: Top 3 performers highlighted (Gold, Silver, Bronze)
- **Gradient Backgrounds**: Beautiful gradient backgrounds throughout the app
- **Mobile Responsive**: Optimized for all screen sizes

## 📋 Quiz Topics Available

### Built-in Topics
- **Python** 🐍: 10 questions on Python programming
- **Java** ☕: 10 questions on Java programming
- **HTML** 🌐: 10 questions on HTML markup
- **CSS** 🎨: 10 questions on CSS styling

### Custom Topics
- Admins can create unlimited custom topics
- Each quiz can have multiple questions
- Questions can be added incrementally

## 🚀 How to Use

### For Users

#### 1. **Login**
- Go to the home page
- Enter your username and password
- Demo accounts:
  - Username: `user`, Password: `quiz123`
  - Username: `student`, Password: `test`
  - Username: `vishnu`, Password: `2007`

#### 2. **Start a Quiz**
- Click "Start Quiz" or go to Topics from dashboard
- Select a topic
- Answer all questions (10 seconds per question)
- Your score is calculated automatically

#### 3. **View Results**
- After completing a quiz, see your score and performance rating
- Results are automatically saved to the leaderboard
- Rating: Excellent (90%+), Very Good (80%+), Good (70%+), Average (60%+), Need Practice

#### 4. **Check Leaderboard**
- View global rankings of all users
- See your personal statistics
- Compare your performance with others

### For Admins

#### 1. **Admin Login**
- Username: `admin`, Password: `password123`
- You'll see "ADMIN" badge in the navbar

#### 2. **Create New Quiz**
- Click "Create New Quiz" from admin panel
- Enter topic name (new or existing)
- Add question and 4 unique options
- Select the correct answer
- Click "Add Question" to add more questions
- Click "Save & Finish" when done

#### 3. **Manage Quizzes**
- Go to "Manage Quizzes"
- View all available quizzes
- Delete custom quizzes using the delete button
- Built-in quizzes cannot be deleted

#### 4. **Monitor Performance**
- Check the leaderboard
- View user statistics
- Track quiz completion rates

## 📊 Scoring System

- **Total Possible Score**: Equals the number of questions (10 by default)
- **Score Calculation**: 1 point per correct answer
- **Performance Ratings**:
  - 🏆 90%+ : Excellent
  - ⭐ 80%+ : Very Good
  - ⭐⭐ 70%+ : Good
  - ⭐⭐⭐ 60%+ : Average
  - ⭐⭐⭐⭐ Below 60%: Need Practice

## ⏱️ Quiz Rules

- **Time Limit**: 10 seconds per question
- **Auto-Advance**: Questions automatically advance when time runs out
- **Instant Feedback**: Correct/incorrect answers are highlighted
- **No Cheating**: Cannot go back to previous questions

## 📁 Project Structure

```
quiz app/
├── app.py                    # Main Flask application
├── models.py                # Database models (optional)
├── requirements.txt         # Python dependencies
├── quiz_data/               # Folder for custom quiz data
│   ├── python.json
│   ├── java.json
│   ├── html.json
│   ├── css.json
│   └── [custom topics].json
├── static/
│   └── style.css           # Professional styling & animations
├── templates/              # HTML templates
│   ├── login.html          # Login page
│   ├── home.html           # Dashboard (admin & user)
│   ├── topics.html         # Topic selection
│   ├── quiz.html           # Quiz interface
│   ├── result.html         # Results page
│   ├── create.html         # Quiz creation (admin only)
│   └── leaderboard.html    # Global leaderboard & stats
└── leaderboard.json        # User scores & rankings
```

## 🔧 Installation & Setup

### Requirements
- Python 3.7+
- Flask 2.0+

### Installation Steps

1. **Clone or download the project**
   ```bash
   cd "quiz app"
   ```

2. **Create virtual environment** (optional but recommended)
   ```bash
   python -m venv venv
   source venv/Scripts/activate  # On Windows
   ```

3. **Install dependencies**
   ```bash
   pip install flask
   ```

4. **Run the application**
   ```bash
   python app.py
   ```

5. **Open in browser**
   ```
   http://localhost:5000
   ```

## 💾 Data Storage

- **Quiz Questions**: Stored in `quiz_data/` folder as JSON files
- **Leaderboard**: Stored in `leaderboard.json`
- **User Credentials**: Stored in `app.py` (for demo purposes)

### Adding New User Accounts

Edit the `users` dictionary in `app.py`:
```python
users = {
    "admin": "password123",
    "user": "quiz123",
    "newuser": "newpassword",  # Add your user here
}
```

## 🎯 Key Technologies

- **Backend**: Flask (Python web framework)
- **Frontend**: HTML5, CSS3, JavaScript
- **Styling**: Custom CSS with animations and gradients
- **Data Storage**: JSON files
- **Session Management**: Flask sessions

## 🚨 Admin-Only Features

Users cannot access:
- Quiz creation page (`/create`)
- Quiz deletion
- Admin dashboard features
- Attempting to access will redirect to home

## 📈 Performance Tips

1. **Add More Questions**: Create quizzes with 10+ questions for better assessment
2. **Review Results**: Check leaderboard regularly to identify top performers
3. **Clear Cache**: Old quiz data remains even after deletion (feature)
4. **Monitor Leaderboard**: Track user engagement through rankings

## 🐛 Troubleshooting

### Quiz not showing questions?
- Check if quiz data exists in `quiz_data/` folder
- Verify JSON file formatting
- Check browser console for JavaScript errors

### Leaderboard not updating?
- Verify `leaderboard.json` file exists
- Check file permissions
- Restart the application

### Admin features not working?
- Verify logged in as admin (username: `admin`)
- Check if admin badge appears in navbar
- Clear browser cache and login again

## 🔐 Security Notes

- **For Production**: Use proper database (SQLAlchemy, MongoDB, etc.)
- **For Production**: Use hashed passwords (bcrypt, Werkzeug)
- **For Production**: Implement CSRF protection
- **Current Setup**: Demo only, use only for learning/testing

## 📝 Future Enhancements

- [ ] Database integration (SQLAlchemy)
- [ ] User registration
- [ ] Password encryption
- [ ] Question editing
- [ ] Category filtering
- [ ] Achievement badges
- [ ] Difficulty levels
- [ ] Time-based challenges
- [ ] Mobile app version
- [ ] Multiplayer quizzes

## 👨‍💻 Author

Created as a professional quiz platform for learning and assessment.

## 📄 License

Free to use and modify for educational purposes.

---

**Happy Quizzing!** 🎉 Test your knowledge and climb the leaderboard! 🏆
