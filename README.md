# Project Name: Dawn News Pothole Web Scraper 

### 1. Project Overview
* **Target Website:** https://www.dawn.com/search?cx=016184311056644083324%3Aa1i8yd7zymy&cof=FORID%3A10&ie=UTF-8&q=pothole
* **Data Fields Extracted:** Title, Link, Description
* **Tools Used:** Python, Selenium, webdriver-manager

### 2. Setup Instructions
1. Clone this repo: `git clone https://github.com/f23bscs031/web-scraping-pothole.git`
2. Install dependencies: `pip install -r requirements.txt`
3. Run script: `python scraper.py`

### 3. Challenges & Solutions
* The main challenge was scraping data from a website with dynamically loaded (JavaScript) content. Initially, static scraping methods did not work. This was solved by using Selenium to render the page and wait (`time.sleep()`) for elements to load before extracting data using CSS selectors.