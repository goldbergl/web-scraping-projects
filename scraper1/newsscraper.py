import requests
from bs4 import BeautifulSoup
import csv

url = 'https://www.bbc.com/news'

csv_file = open('news.csv', 'w', newline='', encoding='utf-8-sig')

csv_writer = csv.writer(csv_file)
csv_writer.writerow(['title','summary','link'])

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                  "AppleWebKit/537.36 (KHTML, like Gecko) "
                  "Chrome/138.0.0.0 Safari/537.36"
}

response = requests.get(url, headers=headers)
soup = BeautifulSoup(response.text, "lxml")

for article in soup.find_all('div', attrs={'data-testid':'dundee-card'}):
    link_tag = article.find('a', attrs={'href':True})
    title_tag = article.find('h2', attrs={'data-testid':'card-headline'})
    summary_tag = article.find('p', attrs={'data-testid':'card-description'})

    if title_tag and summary_tag and link_tag:
        link = link_tag['href']
        title = title_tag.get_text(strip=True)
        summary = summary_tag.get_text(strip=True)

        csv_writer.writerow([title, summary, link])

        print(title)
        print(summary)
        print(link)
        print()

csv_file.close()