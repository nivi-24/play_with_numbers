
🧩 Overview

Play with Numbers is a fun and interactive Django web app that checks different types of special numbers like Prime, Armstrong, Perfect, Neon, Spy, Palindrome, Happy, and more.
It combines Python logic with Django web technology to help users understand number properties visually and interactively.

💻 Tech Stack

->Frontend: HTML, CSS, Bootstrap

->Backend: Python, Django

->Template Engine: Django Templates

->Logic: Core Python number algorithms

⚙️ Features Implemented

✅ Prime / Composite Number Check
✅ Armstrong, Disarium, Neon, and Spy Numbers
✅ Perfect, Emirp, and Palyprime Numbers
✅ Reverse and Palindrome Number
✅ Integer ↔ Binary Conversion
✅ Evil / Odious Number Classification
✅ Happy and Harshad Numbers

Each number logic is implemented using basic Python loops, conditions, and mathematical operations, displayed neatly through Django templates.

🧠 How It Works

User enters a number in the input field.

Django receives the number through a POST request.

The corresponding Python logic checks the condition.

Result is displayed with a short description and example.

🚀 How to Run

->Clone the repository

git clone https://github.com/your-username/play-with-numbers.git
cd play-with-numbers


->Create a virtual environment and activate it

python -m venv venv
venv\Scripts\activate   # For Windows


->Install dependencies

pip install django


->Run the server

python manage.py runserver


->Open the app in browser:
👉 http://127.0.0.1:8000

🎨 UI Snapshot

Each number type appears as a card with image and link, leading to an input form where the user checks a number and gets an instant result.

🪄 Highlights

Uses Django views for backend logic

Clean and responsive Bootstrap-based UI

Demonstrates Python mathematical concepts

Great for beginners learning Django + logic building

👩‍💻 Author

Nivetha
Built with ❤️ using Django, Python, and web technologies.
