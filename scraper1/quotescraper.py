from bs4 import BeautifulSoup
import requests
import csv
from urllib.parse import urljoin

base_url = 'https://quotes.toscrape.com/'
url = base_url

csv_file = open('quotes.csv', 'w', newline='', encoding='utf-8-sig')

csv_writer = csv.writer(csv_file)
csv_writer.writerow(['quote','author','tags'])

while url:
    source = requests.get(url)
    soup = BeautifulSoup(source.text, 'lxml')

    for full_quote in soup.find_all('div', class_='quote'):
        quote_text = full_quote.find('span', class_='text').text
        author = full_quote.find('small', class_='author').text

        tags = ''
        
        tags = [tag.text for tag in full_quote.find_all('a', class_='tag')]
        tags_str = ', '.join(tags)


        print(quote_text)
        print(author)
        print(tags_str)
        print()

        csv_writer.writerow([quote_text, author, tags_str])

    next_page = soup.find('li', class_='next')
    if next_page:
        next_link = next_page.a['href']
        url = urljoin(url, next_link)
    else:
        url = None

csv_file.close()