🔐 GuardianEye
AI-Powered Web Defacement & Mobile Security Scanner

🚀 A smart cybersecurity platform that detects website tampering and analyzes Android apps for potential threats — all in one place.

🌟 Overview

GuardianEye is a Python + Streamlit-based cybersecurity tool designed to detect website defacement and mobile app vulnerabilities. It combines computer vision, static analysis, and machine learning to provide fast and reliable security insights.

⚡ Key Features

✨ Web Defacement Detection (SSIM-based)
📱 Android APK Security Scanner
🔍 Vulnerability Detection (XSS, SQLi, Headers)
🤖 AI Threat Prediction (ML Model)
📊 Interactive UI with analytics-ready design

🧠 How It Works (Flowcharts)
🌐 Web Defacement Detection Flow
        User Inputs URL
               ↓
     Capture Baseline Snapshot
               ↓
     Capture Current Snapshot
               ↓
      Image Preprocessing
               ↓
     SSIM Comparison (OpenCV)
               ↓
   Change % > Threshold ?
        ↓            ↓
      YES           NO
       ↓             ↓
  🚨 Alert       ✅ Safe
📱 Mobile App Scanner Flow
        Upload APK File
               ↓
      Androguard Analysis
               ↓
   Extract Permissions & Data
               ↓
   Identify Risky Permissions
               ↓
   Generate Security Report
               ↓
      Threat Level Output
🤖 AI Threat Prediction Flow
   Input Features:
   - Change %
   - Vulnerabilities Count
   - Risky Permissions
               ↓
     ML Model (Random Forest)
               ↓
      Threat Score Generated
               ↓
   🟢 Low | 🟡 Medium | 🔴 High
🛠️ Full Tech Stack
💻 Core Technologies
Python – Main programming language
Streamlit – Web app UI & deployment
🧠 Machine Learning
Scikit-learn – Random Forest model
Pandas / NumPy – Data handling
👁️ Computer Vision
OpenCV – Image processing
SSIM (Structural Similarity Index) – Defacement detection
🔐 Security Analysis
Androguard – APK reverse analysis
Custom Vulnerability Scanner – XSS, SQLi, headers
🎨 UI/UX
Streamlit Components
Interactive charts (future-ready)
📂 Project Structure
guardianeye/
│
├── main.py
├── web_defacement.py
├── vulnerability_scanner.py
├── apk_analyzer.py
├── ai_threat_predictor.py
├── config.py
├── requirements.txt
└── data/
    └── training_data.csv
🚀 Installation
git clone https://github.com/your-username/guardianeye.git
cd guardianeye
pip install -r requirements.txt
streamlit run main.py
🎯 Use Cases
🔐 Website integrity monitoring
📱 APK security analysis
🧑‍💻 Cybersecurity learning projects
⚡ Quick vulnerability assessment
🔮 Future Enhancements
📊 Real-time dashboards (charts, graphs)
☁️ Cloud-based monitoring
🔔 Auto-alert system
🤖 Advanced deep learning models
👨‍💻 Author

Abhishek
AI/ML Engineer | Cybersecurity Enthusiast

⭐ Support

If you like this project:

⭐ Star this repo
🍴 Fork it
🚀 Share it
