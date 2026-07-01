from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import csv
import time

URL = "https://tryhackme.com/p/Nativeacan?tab=completed-rooms"

options = Options()
service = Service("/usr/bin/chromedriver")
driver = webdriver.Chrome(service=service, options=options)
wait = WebDriverWait(driver, 20)

driver.get(URL)

input("Log into TryHackMe if needed, make sure Completed Rooms page 1 is open, then press ENTER...")

all_rooms = []
seen = set()

def scrape_visible_rooms(page_number):
    time.sleep(1)

    cards = wait.until(
        EC.presence_of_all_elements_located(
            (By.CSS_SELECTOR, "a[href^='/room/']")
        )
    )

    page_rooms = []

    for card in cards:
        try:
            if not card.is_displayed():
                continue

            title = card.find_element(By.TAG_NAME, "h2").text.strip()

            if not title or title in seen:
                continue

            try:
                description = card.find_element(By.CSS_SELECTOR, "[data-content='content'] p").text.strip()
            except:
                description = ""

            try:
                difficulty = card.find_element(By.CSS_SELECTOR, "[data-testid='difficulty-label'] p").text.strip()
            except:
                difficulty = ""

            href = card.get_attribute("href")

            room = {
                "page": page_number,
                "title": title,
                "description": description,
                "difficulty": difficulty,
                "url": href
            }

            page_rooms.append(room)
            all_rooms.append(room)
            seen.add(title)

        except:
            continue

        print(f"\nPage {page_number}: found {len(page_rooms)} new rooms")

    for room in page_rooms:
        print(f"- {room['title']} ({room['difficulty']})")


for page_number in range(1, 9):
    scrape_visible_rooms(page_number)

    if page_number < 8:
        input(
            f"\nClick page {page_number + 1} in TryHackMe, "
            "wait for the cards to update, then press ENTER..."
        )


with open("completed_rooms_all.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(
        file,
        fieldnames=["page", "title", "description", "difficulty", "url"]
    )
    writer.writeheader()
    writer.writerows(all_rooms)

driver.quit()

print(f"\nSaved completed_rooms_all.csv with {len(all_rooms)} rooms.")