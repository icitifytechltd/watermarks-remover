Watermark Remover Web App
A simple yet powerful web application for removing image watermarks or backgrounds.
Built with Flask, Rembg, and Pillow — with options for automatic removal or manual drag-to-select watermark erasing.

🚀 Features
Automatic Mode – Removes watermarks or backgrounds instantly with AI.

Manual Mode – Drag to select the area you want to erase.

Drag-and-Drop Upload – Quick and easy image selection.

Responsive Design – Works on desktop and mobile.

Lightweight & Fast – Optimized for quick uploads and processing.

Custom Footer – Credits to ICITIFY TECH Team.

🛠️ Installation
1. Clone the Repository
bash
Copy
Edit
git clone https://github.com/your-username/watermark-remover.git
cd watermark-remover
2. Create Virtual Environment & Install Requirements
bash
Copy
Edit
python -m venv venv
source venv/bin/activate   # Mac/Linux
venv\Scripts\activate      # Windows

pip install -r requirements.txt
3. Run the App Locally
bash
Copy
Edit
python app.py
Then visit:

cpp
Copy
Edit
http://127.0.0.1:5000
📂 Project Structure
php
Copy
Edit
watermark-remover/
│
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
├── .gitignore             # Ignored files for Git
├── README.md              # Project documentation
│
├── templates/             # HTML templates
│   └── index.html
│
└── static/                # Static files (CSS, JS)
    ├── style.css
    └── script.js
📦 Deployment on Namecheap
Push this project to GitHub.

Link your Namecheap hosting with GitHub via cPanel → Setup Node.js/Python App.

Install dependencies using:

bash
Copy
Edit
pip install -r requirements.txt
Set the entry point to:

Copy
Edit
app.py
Restart the app from cPanel.

👨‍💻 Developed By
ICITIFY TECH Team
📧 info@icitifytech.com
🌐 https://icitifytech.com