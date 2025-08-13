import requests
from bs4 import BeautifulSoup
import csv

url = "https://remotive.com/remote-jobs/software-dev"

csv_file = open('jobs.csv', 'w', newline='', encoding='utf-8-sig')

csv_writer = csv.writer(csv_file)
csv_writer.writerow(['title','company','salary','location'])

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                  "AppleWebKit/537.36 (KHTML, like Gecko) "
                  "Chrome/138.0.0.0 Safari/537.36"
}

response = requests.get(url, headers=headers)
soup = BeautifulSoup(response.text, "lxml")

for job in soup.find_all('li', class_='tw-cursor-pointer'):

    job_title_tag = job.find('span', class_='remotive-bold')
    company_tag = job.find('span', class_='remotive-bold tw-hidden md:tw-block', attrs={'style':False})
    salary_tag = job.find('span', class_='job-tile-salary tag-small remotive-tag-light tw-flex')
    location_tag = job.find('span', class_='job-tile-location tag-small remotive-tag-light tw-flex')

    if job_title_tag and company_tag and salary_tag and location_tag:

        job_title = job_title_tag.get_text(strip=True)
        company = company_tag.get_text(strip=True)
        salary = salary_tag.get_text(strip=True)
        location = location_tag.get_text(strip=True)

        csv_writer.writerow([job_title, company, salary, location])

        print(job_title)
        print(company)
        print(salary)
        print(location)
        print()
        
csv_file.close()