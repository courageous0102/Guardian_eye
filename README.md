<div align="center">

# 🛡️ GuardianEye

**AI-Powered Web & Mobile Security Dashboard**

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue?logo=python&logoColor=white)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Built%20with-Streamlit-FF4B4B?logo=streamlit&logoColor=white)](https://streamlit.io/)
[![OpenAI](https://img.shields.io/badge/OpenAI-GPT--3.5-412991?logo=openai&logoColor=white)](https://openai.com/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

</div>

---

## 🚀 Overview

**GuardianEye** is an intelligent, all-in-one security dashboard that protects your web and mobile assets using cutting-edge AI and computer vision. It combines **web defacement detection**, **vulnerability scanning**, and **APK malware analysis** into a sleek, interactive Streamlit interface — powered by OpenAI GPT-3.5 for real-time security insights.

---

## ✨ Features

| Module | Description | Tech Highlights |
|--------|-------------|-----------------|
| 🌐 **Web Defacement Detection** | Captures live screenshots of websites and compares them against a stored baseline using OpenCV + SSIM to detect visual tampering. | `Selenium`, `OpenCV`, `scikit-image` |
| 🔍 **Vulnerability Scanner** | Analyzes HTTP response headers (HSTS, CSP, X-Frame-Options) and HTTPS enforcement to flag security misconfigurations. | `requests`, `plotly` |
| 📱 **APK Scanner** | Extracts and analyzes Android APK permissions to detect dangerous access levels (SMS, CALL, LOCATION, etc.). | `androguard` |
| 🤖 **AI Security Engine** | Feeds all scan results into OpenAI GPT-3.5 to generate actionable risk assessments, attack predictions, and remediation advice. | `OpenAI API`, `python-dotenv` |

---

## 🔄 Workflow

```mermaid
flowchart TD
    A[👤 User] -->|Selects Module| B{Dashboard}
    B -->|🌐 URL| C[Web Defacement Detector]
    B -->|🔍 URL| D[Vulnerability Scanner]
    B -->|📱 APK| E[APK Scanner]

    C -->|Screenshot + SSIM| F[Scan Engine]
    D -->|HTTP Header Audit| F
    E -->|Permission Extraction| F

    F -->|Structured Results| G[🤖 AI Security Engine]
    G -->|GPT-3.5 Analysis| H[Risk Report]

    H -->|Plotly Charts| I[📊 Interactive Visualization]
    H -->|Text Insights| I

    I -->|Actionable Advice| A
```

---

## 🖼️ Preview

> The dashboard features a dark futuristic UI with glassmorphism cards, animated progress bars, real-time gauges, and AI-generated insights.

---

## 🛠️ Tech Stack

<div align="center">

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![OpenCV](https://img.shields.io/badge/OpenCV-5C3EE8?style=for-the-badge&logo=opencv&logoColor=white)
![Selenium](https://img.shields.io/badge/Selenium-43B02A?style=for-the-badge&logo=selenium&logoColor=white)
![Plotly](https://img.shields.io/badge/Plotly-3F4F75?style=for-the-badge&logo=plotly&logoColor=white)
![OpenAI](https://img.shields.io/badge/OpenAI-412991?style=for-the-badge&logo=openai&logoColor=white)

</div>

---

## ⚡ Quick Start

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/yourusername/guardianeye.git
cd guardianeye
```

### 2️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

### 3️⃣ Configure Environment Variables

Create a `.env` file in the root directory and add your OpenAI API key:

```env
OPENAI_API_KEY=your_openai_api_key_here
```

### 4️⃣ Run the Dashboard

```bash
streamlit run main.py
```

The app will automatically open at `http://localhost:8501`.

---

## 📁 Project Structure

```
Guardian_eye/
│
├── main.py                          # Streamlit application entry point
├── setup.py                         # Automated project scaffold script
├── requirements.txt                 # Python dependencies
├── .env                             # Environment variables (not tracked)
│
├── modules/
│   ├── __init__.py
│   ├── web_defacement.py            # Screenshot comparison & SSIM engine
│   ├── vulnerability_scanner.py     # HTTP security header auditor
│   ├── apk_scanner.py               # APK permission analyzer
│   └── ai_engine.py                 # OpenAI GPT-3.5 integration
│
├── baseline/
│   └── baseline.png                 # Stored baseline screenshot for comparison
│
└── temp.png                         # Temporary current screenshot during scan
```

---

## 🔐 Environment Variables

| Variable | Description | Required |
|----------|-------------|----------|
| `OPENAI_API_KEY` | Your OpenAI API key for AI security analysis | ✅ Yes |

---

## 📋 Requirements

```text
streamlit
requests
beautifulsoup4
opencv-python
scikit-image
selenium
webdriver-manager
androguard
openai==1.30.0
httpx==0.27.0
python-dotenv
plotly
```

> **Note:** Ensure Google Chrome is installed on your system for Selenium WebDriver to function correctly.

---

## 🧠 How It Works

### Web Defacement Detection
1. **Baseline Capture** — Selenium takes a headless screenshot of the target website and stores it.
2. **Live Scan** — A new screenshot is captured and resized to match the baseline.
3. **SSIM Comparison** — OpenCV converts both images to grayscale and computes a similarity score.
4. **Risk Gauge** — A Plotly gauge visualizes the defacement risk percentage.
5. **AI Analysis** — GPT-3.5 interprets the change score and suggests remediation steps.

### Vulnerability Scanner
1. **Header Audit** — The scanner checks for the presence of critical security headers (`Strict-Transport-Security`, `X-Frame-Options`, `Content-Security-Policy`).
2. **HTTPS Check** — Validates whether the connection is encrypted.
3. **Bar Chart** — Missing headers are visualized using Plotly.
4. **AI Analysis** — GPT-3.5 explains the risk exposure and suggests hardening fixes.

### APK Scanner
1. **Permission Extraction** — `androguard` parses the APK manifest and lists all requested permissions.
2. **Dangerous Filter** — Flags permissions involving SMS, calls, contacts, location, and audio recording.
3. **Risk Scoring** — Each dangerous permission adds to a cumulative risk score (max 100).
4. **AI Analysis** — GPT-3.5 evaluates the permission profile and warns about potential spyware/malware behavior.

---

## 🛣️ Roadmap

- [ ] Add SQL Injection & XSS payload scanner
- [ ] Integrate VirusTotal API for APK hash verification
- [ ] Email / Slack alerting for critical defacement events
- [ ] PDF report export with charts and AI insights
- [ ] Multi-language support for AI analysis

---

## 🤝 Contributing

Contributions are welcome! Please fork the repository and submit a pull request.

1. Fork the Project
2. Create your Feature Branch (`git checkout -b feature/AmazingFeature`)
3. Commit your Changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the Branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

---

## 📄 License

Distributed under the **MIT License**. See `LICENSE` for more information.

---

<div align="center">

**Built with ❤️ for a safer web.**

</div>

