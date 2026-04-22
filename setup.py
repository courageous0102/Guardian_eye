import os


folders = [
    "guardianeye",
    "guardianeye/modules",
    "guardianeye/baseline"
]

files = {

"guardianeye/modules/__init__.py": "",

"guardianeye/modules/web_defacement.py": """import cv2
import time
import os
from skimage.metrics import structural_similarity as ssim
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager

class WebDefacementDetector:

    def __init__(self):
        self.baseline_dir = "baseline"
        os.makedirs(self.baseline_dir, exist_ok=True)

    def capture(self, url, path):
        options = Options()
        options.add_argument("--headless")

        driver = webdriver.Chrome(ChromeDriverManager().install(), options=options)
        driver.get(url)
        time.sleep(3)
        driver.save_screenshot(path)
        driver.quit()

    def set_baseline(self, url):
        path = f"{self.baseline_dir}/baseline.png"
        self.capture(url, path)
        return path

    def detect(self, url):
        baseline = f"{self.baseline_dir}/baseline.png"
        current = "temp.png"

        self.capture(url, current)

        img1 = cv2.imread(baseline)
        img2 = cv2.imread(current)

        img2 = cv2.resize(img2, (img1.shape[1], img1.shape[0]))

        gray1 = cv2.cvtColor(img1, cv2.COLOR_BGR2GRAY)
        gray2 = cv2.cvtColor(img2, cv2.COLOR_BGR2GRAY)

        score, _ = ssim(gray1, gray2, full=True)
        change = (1 - score) * 100

        return score, change
""",

"guardianeye/modules/vulnerability_scanner.py": """import requests

class VulnerabilityScanner:

    def scan(self, url):
        result = {
            "missing_headers": [],
            "status": "Safe"
        }

        try:
            res = requests.get(url)

            headers = [
                "Strict-Transport-Security",
                "X-Frame-Options",
                "Content-Security-Policy"
            ]

            for h in headers:
                if h not in res.headers:
                    result["missing_headers"].append(h)

            if len(result["missing_headers"]) > 1:
                result["status"] = "Risky"

        except Exception as e:
            result["error"] = str(e)

        return result
""",

"guardianeye/main.py": """import streamlit as st
from modules.web_defacement import WebDefacementDetector
from modules.vulnerability_scanner import VulnerabilityScanner

st.set_page_config(page_title="GuardianEye", layout="centered")

st.title("🛡️ GuardianEye Security Tool")

menu = st.sidebar.selectbox("Select Module", [
    "Web Defacement Detection",
    "Vulnerability Scanner"
])

wd = WebDefacementDetector()
vs = VulnerabilityScanner()

if menu == "Web Defacement Detection":

    st.subheader("🌐 Web Defacement Detection")

    url = st.text_input("Enter Website URL")

    if st.button("Set Baseline"):
        if url:
            wd.set_baseline(url)
            st.success("Baseline Saved")
        else:
            st.warning("Enter URL first")

    if st.button("Scan Website"):
        if url:
            score, change = wd.detect(url)
            st.write(f"Similarity Score: {score:.2f}")
            st.write(f"Change Percentage: {change:.2f}%")

            if change > 15:
                st.error("⚠️ Possible Defacement Detected!")
            else:
                st.success("✅ Website looks normal")
        else:
            st.warning("Enter URL first")

elif menu == "Vulnerability Scanner":

    st.subheader("🔍 Vulnerability Scanner")

    url = st.text_input("Enter Website URL")

    if st.button("Scan"):
        if url:
            result = vs.scan(url)

            st.write("Missing Headers:", result["missing_headers"])
            st.write("Status:", result["status"])

        else:
            st.warning("Enter URL first")
""",

"guardianeye/requirements.txt": """streamlit
requests
beautifulsoup4
opencv-python
scikit-image
selenium
webdriver-manager
"""
}


for folder in folders:
    os.makedirs(folder, exist_ok=True)


for path, content in files.items():
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)

print("✅ Project created successfully!")