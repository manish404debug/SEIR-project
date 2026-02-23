import sys
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from bs4 import BeautifulSoup
import time


def get_page_data(driver, url):
        driver.get(url)
        time.sleep(3)

        page_source = driver.page_source
        soup = BeautifulSoup(page_source, "html.parser")

        title = soup.title.string.strip() if soup.title else "No Title"

        body_text = soup.get_text(separator="\n", strip=True)

        links = []
        elements = driver.find_elements(By.TAG_NAME, "a")
        for element in elements:
            href = element.get_attribute("href")
            if href:
                links.append(href)

        print("URL:", url)
        print("Title:", title)
        print("Body Text:\n", body_text)
        print("Links:")
        for link in links:
            print(link)

        print("\n" + "="*60 + "\n")



if __name__ == "__main__":
    if len(sys.argv) != 3:
        
        sys.exit(1)

    url1 = sys.argv[1]
    url2 = sys.argv[2]

    chrome_options = Options()
    chrome_options.add_argument("--start-maximized")

    driver = webdriver.Chrome(options=chrome_options)

    get_page_data(driver, url1)
    get_page_data(driver, url2)

    driver.quit()