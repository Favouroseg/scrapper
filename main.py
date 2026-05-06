from bs4 import BeautifulSoup
import requests
import pandas as pd
from fastapi import FastAPI, Query
from apscheduler.schedulers.background import BackgroundScheduler
from contextlib import asynccontextmanager
import uvicorn
import os


scheduler = BackgroundScheduler()


# ─── App Startup / Shutdown ─────────────────────────────────────────────────────

@asynccontextmanager
async def lifespan(app: FastAPI):
    # startup
    scheduler.start()
    print("[Scheduler] Started — scraping every 1 hour.")
    yield
    # shutdown
    scheduler.shutdown()
    print("[Scheduler] Stopped.")

app = FastAPI(title="Job Scraper API" , lifespan=lifespan)



JOBS_FILE = "jobs.csv"
SCRAPE_URL = "https://realpython.github.io/fake-jobs/"


def scrape_jobs(interest: str = ""):
    """Scrape jobs from the site and save to CSV."""
    html_text = requests.get(SCRAPE_URL).text
    soup = BeautifulSoup(html_text, "lxml")
    careers = soup.find_all("div", class_="card")

    job_list = []

    for career in careers:
        job = career.find("h2", class_="title is-5").text
        person = career.find("h3", class_="subtitle is-6 company").text
        apply = career.find_all("a", class_="card-footer-item")[1]["href"]

        job_list.append({
            "Job Title": job,
            "Company": person,
            "Apply": apply
        })

    df = pd.DataFrame(job_list)

    if interest:
        df = df[df["Job Title"].str.contains(interest, case=False)]

    df.to_csv(JOBS_FILE, index=False)
    print(f"[Scraper] Saved {len(df)} jobs to {JOBS_FILE}")
    return df


# ─── Cron Job ──────────────────────────────────────────────────────────────────
# Runs every hour automatically. Change 'hours=1' to e.g. 'minutes=30' as needed.
scheduler.add_job(scrape_jobs, "interval", hours=1, id="auto_scrape")


# ─── FastAPI Routes ─────────────────────────────────────────────────────────────

@app.get("/")
def root():
    return {"message": "Job Scraper API is running. Visit /docs for all endpoints."}


@app.get("/scrape")
def scrape_now(interest: str = Query(default="", description="Job keyword to filter by")):
    """Trigger a scrape immediately with an optional keyword filter."""
    df = scrape_jobs(interest=interest)
    return {
        "message": f"Scraped and saved {len(df)} jobs",
        "keyword": interest or "none",
        "jobs": df.to_dict(orient="records")
    }


@app.get("/jobs")
def get_jobs(interest: str = Query(default="", description="Filter jobs by keyword")):
    """Return jobs from the last saved CSV, with optional keyword filter."""
    if not os.path.exists(JOBS_FILE):
        return {"message": "No jobs file found. Hit /scrape first.", "jobs": []}

    df = pd.read_csv(JOBS_FILE)

    if interest:
        df = df[df["Job Title"].str.contains(interest, case=False)]

    return {
        "total": len(df),
        "keyword": interest or "none",
        "jobs": df.to_dict(orient="records")
    }


@app.get("/status")
def scheduler_status():
    """Check if the cron scheduler is running and see next run time."""
    jobs = scheduler.get_jobs()
    return {
        "scheduler_running": scheduler.running,
        "scheduled_jobs": [
            {
                "id": j.id,
                "next_run": str(j.next_run_time)
            }
            for j in jobs
        ]
    }




# ─── Run ────────────────────────────────────────────────────────────────────────
def main() -> None:
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=False)


if __name__ == "__main__":
    main()