# ApnaCare 🏥

**Real-time family health monitoring web app — especially for NRI families to keep track of their loved ones back home.**

## 📌 About the Project

ApnaCare ek web application hai jo family members (especially parents/elders) ki health ko real-time mein monitor karne ke liye banaya gaya hai. Ye specially un NRI families ke liye useful hai jo apne parents ki health remotely track karna chahte hain.

Ye ek college mini project hai, jo end-to-end (frontend + backend + database) khud banaya gaya hai.

## ✨ Features

- 👨‍👩‍👧 **Parent & Child Dashboards** — Alag-alag view for family members
- 🩺 **BP & Sugar Tracking** — Health vitals ko log aur monitor karna
- 💊 **Medicine Reminders** — Timely medication alerts
- 🚨 **SOS Alerts** — Emergency ke time turant alert bhejna
- 📈 **Trend Visualization** — Chart.js ke through health trends dekhna

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| Backend | Flask (Python) |
| Database | MySQL (5 tables) |
| Frontend | HTML, CSS, JavaScript |
| Charts | Chart.js |
| Deployment | Render.com (app) + Railway.app (database) |

## 🚀 Live Demo

> _Add your deployed link here_
> Example: [https://apnacare.onrender.com](https://apnacare.onrender.com)

## ⚙️ Installation & Setup

1. Clone the repository
   ```bash
   git clone https://github.com/jigyasapatidar539-hash/ApnaCare.git
   cd ApnaCare
   ```
2. Create a virtual environment & install dependencies
   ```bash
   python -m venv venv
   venv\Scripts\activate      # Windows
   pip install -r requirements.txt
   ```
3. Configure your MySQL database credentials in the config/`.env` file
4. Run the app
   ```bash
   python app.py
   ```
5. Open `http://localhost:5000` in your browser

## 📂 Project Structure

```
ApnaCare/
├── app.py
├── static/
│   ├── css/
│   └── js/
├── templates/
├── requirements.txt
└── README.md
```

## 🗄️ Database Schema

Project mein 5 MySQL tables use hui hain (users, health records, reminders, alerts, etc.) — Flask routes ke through inko manage kiya gaya hai.

## 👩‍💻 Author

**Jigyasa Patidar**
2nd Year B.Tech (AI & Data Science) — CDGI, Indore
GitHub: [jigyasapatidar539-hash](https://github.com/jigyasapatidar539-hash)

## 📄 License

This project is open for educational purposes.
