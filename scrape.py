from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import pandas as pd
import time
import re
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
driver.get("https://www.imdb.com/chart/top/")
time.sleep(8) 
rows = driver.find_elements(By.CSS_SELECTOR, "li.ipc-metadata-list-summary-item")
movies = []
rank = 1
print("Rows found:", len(rows))
for i in rows :
    try:
        title = i.find_element(By.CSS_SELECTOR, "h3").text
        rating = i.find_element(By.CSS_SELECTOR, "span.ipc-rating-star--rating").text
        text= i.text
        match= re.search(r'\b(19|20)\d{2}\b',text)
        year = match.group() if match else "N/A"
        movies.append({
            "RANK": rank,
            "TITLE": title,
            "YEAR": year,
            "RATING": rating})
        rank=rank+1
    except Exception as e:
        print("Error:", e)
file= pd.DataFrame(movies)
print("Total movies scraped:", len(file)) 
file.to_csv("imdb_top_250.csv", index=False)
print("✅ SUCCESS: 250 MOVIES SAVED")
driver.quit()