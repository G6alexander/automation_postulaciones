import schedule
import time
from main import run_automation

def start_scheduler():
    schedule.every().day.at("09:00").do(run_automation)

    while True:
        schedule.run_pending()
        time.sleep(60)
