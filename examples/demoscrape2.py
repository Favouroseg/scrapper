#scarping a real website using requests 

from bs4 import BeautifulSoup
import requests
import time



interest = input("What Jobs are you interested in?: ").strip()
print(f"finding {interest}")

def find_job():
    html_text = requests.get("https://realpython.github.io/fake-jobs/").text 
    soup = BeautifulSoup(html_text, "lxml")
    careers = soup.find_all("div", class_="card")

    with open("jobs.txt", "a") as f:
        for index, career in enumerate(careers):
            job = career.find("h2", class_="title is-5").text
            person = career.find("h3" , class_="subtitle is-6 company").text
            Apply = career.find_all("a", class_="card-footer-item")[1]["href"]
 
            if interest  in job:
                f.write(f"The Job is : {job}\n" )
                f.write(f"The Person is: {person}\n")
                f.write(f"Apply: {Apply}\n")
                f.write("\n") 
                
    
        print("file saved to job.txt")


if __name__ =="__main__":
    while True:
        find_job()
        time_wait = int(1)
        print(f"waiting {time_wait} minutes....")
        time.sleep(time_wait * 60)


