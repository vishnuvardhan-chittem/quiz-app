# 🚀 Quick Start Guide

## Get Started in 5 Minutes!

### Step 1: Install Flask
```bash
pip install -r requirements.txt
```

### Step 2: Run the App
```bash
python app.py
```

### Step 3: Open in Browser
```
http://localhost:5000
```

### Step 4: Login with Demo Account
- **User Account**: 
  - Username: `user`
  - Password: `quiz123`
  
- **Admin Account**:
  - Username: `admin`
  - Password: `password123`

---

## 🎮 What to Try First

### As a User
1. ✅ Take a Python quiz
2. ✅ See your score and rating
3. ✅ Check the global leaderboard
4. ✅ Try another quiz to improve your rank

### As an Admin
1. ✅ Create a new custom quiz
2. ✅ Add 3-5 questions
3. ✅ Save the quiz
4. ✅ Switch to user account and take the quiz
5. ✅ View on leaderboard

---

## 📁 Key Files

| File | Purpose |
|------|---------|
| `app.py` | Main application file |
| `static/style.css` | All styling and animations |
| `templates/` | HTML pages |
| `quiz_data/` | Custom quiz questions |
| `leaderboard.json` | User scores & rankings |

---

## 🔧 Customization

### Add Your Own User
Edit `app.py` and add to the `users` dictionary:
```python
users = {
    "admin": "password123",
    "yourname": "yourpassword"  # Add this line
}
```

### Change Quiz Time Limit
In `templates/quiz.html`, find this line:
```javascript
time = 10;  // Change 10 to your desired seconds
```

### Customize Colors
In `static/style.css`, change the color variables:
```css
:root {
    --primary: #6C5CE7;      /* Main color */
    --secondary: #00B894;    /* Secondary color */
    --danger: #FF7675;       /* Alert color */
}
```

---

## 📞 Need Help?

- Check `README.md` for detailed documentation
- All quiz questions are in `quiz_data/` folder
- User data saved in `leaderboard.json`

**Enjoy! 🎉**
