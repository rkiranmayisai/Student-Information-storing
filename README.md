# 🎓 Student Information Management System

A simple web-based Student Information Management System built using **Python (Flask)** and **Supabase Cloud Database**. This application allows users to enter student details through a registration form and securely stores the information in a Supabase PostgreSQL database.

---

## 📌 Features

- Student Registration Form
- Stores student details in Supabase Cloud Database
- Simple and user-friendly interface
- Built using Flask
- Secure cloud database storage
- Easy to set up and run locally

---

## 🛠️ Technologies Used

- Python 3
- Flask
- HTML
- Supabase
- PostgreSQL (Supabase Cloud)
- CSS (Optional)

---

## 📂 Project Structure

```
Student-Information-System/
│
├── app.py              # Main Flask application
├── index.html          # Student Registration Form
├── requirements.txt    # Python dependencies
├── README.md           # Project documentation
```

---

## 📋 Student Information Collected

The application stores the following details:

- Name
- Email
- Age
- Course
- City

---

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/your-username/student-information-system.git
```

### 2. Move into the project directory

```bash
cd student-information-system
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Supabase

Open **app.py** and replace:

```python
SUPABASE_URL = "YOUR_SUPABASE_URL"
SUPABASE_KEY = "YOUR_SUPABASE_API_KEY"
```

with your own Supabase Project URL and API Key.

### 5. Run the application

```bash
python app.py
```

Open your browser and visit:

```
http://127.0.0.1:5000
```

---

## 🗄️ Database

The project uses **Supabase Cloud PostgreSQL Database**.

### Example Table

| Column | Type |
|---------|------|
| id | Integer (Auto Increment) |
| name | Text |
| email | Text |
| age | Integer |
| course | Text |
| city | Text |

---

## 📷 Screenshot

![Student Registration Form]
<img width="1901" height="687" alt="Screenshot 2026-07-18 215513" src="https://github.com/user-attachments/assets/3c7fbce2-4352-4b19-9019-d638e12eecd9" />


---

## 🚀 Future Improvements

- Edit student information
- Delete student records
- Display all student records
- Search functionality
- Login Authentication
- Responsive UI
- Input Validation
- Bootstrap Styling

---

## 📄 Requirements

Example `requirements.txt`

```
Flask
supabase
python-dotenv
```

---

## 👩‍💻 Author

**Reddy Kiranmayi**

B.Tech CSE (Data Science)

GitHub: https://github.com/rkiranmayisai

LinkedIn: https://www.linkedin.com/in/reddy-k07/

---

## ⭐ If you found this project useful

Please consider giving this repository a ⭐ on GitHub.
