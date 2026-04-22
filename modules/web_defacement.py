import cv2
import time
import os
from skimage.metrics import structural_similarity as ssim
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

class WebDefacementDetector:

    def __init__(self):
        self.baseline_dir = "baseline"
        os.makedirs(self.baseline_dir, exist_ok=True)

    def capture(self, url, path):

        if not url.startswith("http"):
            url = "https://" + url

        options = Options()
        options.add_argument("--headless=new")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")

        service = Service(ChromeDriverManager().install())
        driver = webdriver.Chrome(service=service, options=options)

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

        if not os.path.exists(baseline):
            raise Exception("Baseline not set!")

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