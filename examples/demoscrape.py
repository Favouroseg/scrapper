from bs4 import BeautifulSoup

with open("home.html", "r") as file:
    content = file.read()

soup = BeautifulSoup(content, "lxml")
jobs_list = soup.find_all("div", class_="job")

for job in jobs_list:
    job_name = job.find("h2", class_="title").text
    job_company = job.find("p", class_="company").text
    job_location = job.find("p", class_="location").text
    job_pay = job.find("p", class_="salary").text
    job_link = job.find("a", class_="apply")["href"]

    print(f"Title:    {job_name}")
    print(f"Company:  {job_company}")
    print(f"Location: {job_location}")
    print(f"Salary:   {job_pay}")
    print(f"Link:     {job_link}")
    print("-" * 30)