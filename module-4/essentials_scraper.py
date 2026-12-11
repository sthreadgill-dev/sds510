# Packages for opening Chrome, waiting, reading the HTML, and making the data frame
from selenium import webdriver
from time import sleep
from bs4 import BeautifulSoup
import pandas as pd

# Open Chrome, since that's the browser I use.
# I tried Reddit first, but its bot blocker stopped Selenium, so I switched to Mastodon.
driver = webdriver.Chrome()
driver.get('https://mastodon.social/tags/breakthrough')

# Wait 20 seconds so the page finishes loading before scraping
sleep(20)

# Empty list to hold each post as a row
hits = []

# Scrape the page 10 times, scrolling between each pass
for i in range(10):
    # Parse the page live
    bs = BeautifulSoup(driver.page_source,'html.parser')

    # Inspecting the page showed the post text is in this div class
    posts = bs.find_all('div', class_='_comp_status_content__text')

    # Add each post as its own row with the keyword that flagged it and the cleaned text
    hits.extend({'keyword': 'breakthrough', 'text': post.text.strip()}
                for post in posts)

    # Mastodon lazy loads, so scroll down to make more posts load
    driver.execute_script('window.scrollBy(0, 800)')
    sleep(3)

driver.quit()

# Save to CSV. drop_duplicates removes posts doubled up due to scrolling,
pd.DataFrame(hits).drop_duplicates().to_csv('mastodon_keyword_hits.csv', index=False)
