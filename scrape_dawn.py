from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import csv
import time

# setup driver
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))

url = "https://www.dawn.com/search?cx=016184311056644083324%3Aa1i8yd7zymy&cof=FORID%3A10&ie=UTF-8&q=pothole"
driver.get(url)
# allow JS to load results
time.sleep(5) 

# all result blocks
results = driver.find_elements(By.CSS_SELECTOR, ".gsc-webResult")

data = []

for r in results:
    try:
        title_el = r.find_element(By.CSS_SELECTOR, ".gs-title a")
        title = title_el.text
        link = title_el.get_attribute("href")

        try:
            desc = r.find_element(By.CSS_SELECTOR, ".gs-snippet").text
        except:
            desc = ""

        data.append([title, link, desc])

    except:
        continue

driver.quit()

# save to CSV
with open("dawn_pothole_results.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["Title", "Link", "Description"])
    writer.writerows(data)

print("Saved:", len(data), "results")