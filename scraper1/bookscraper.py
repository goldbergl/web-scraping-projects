from bs4 import BeautifulSoup
import requests
import csv
from urllib.parse import urljoin

base_url = 'https://books.toscrape.com/'
url = base_url

csv_file = open('books_information.csv', 'w', newline='', encoding='utf-8')

csv_writer = csv.writer(csv_file)
csv_writer.writerow(['book title','price','book URL'])

while url:
    source = requests.get(url).text
    soup = BeautifulSoup(source, 'lxml')

    for article in soup.find_all('article', class_='product_pod'):
    
        title = article.h3.a['title']
        price = article.find('p', class_='price_color').text
        book_url = urljoin(url, article.h3.a['href'])

        
        print(title)
        print(price)
        print(book_url)
        print()

        csv_writer.writerow([title, price, book_url])

    next_page = soup.find('li', class_='next')
    if next_page:
        next_link = next_page.a['href']
        url = urljoin(url, next_link)
    else:
        url = None

csv_file.close()