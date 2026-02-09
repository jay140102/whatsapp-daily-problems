"""
Scheduler script for cloud deployment
Runs the main script at scheduled time using APScheduler
"""

import logging
from apscheduler.schedulers.blocking import BlockingScheduler
from apscheduler.triggers.cron import CronTrigger
import sys
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent))

from src.config import SEND_HOUR, SEND_MINUTE
from main import main

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

logger = logging.getLogger(__name__)

def run_daily_task():
    """Wrapper to run the main task"""
    logger.info("Scheduled task triggered")
    try:
        main()
    except Exception as e:
        logger.error(f"Error in scheduled task: {str(e)}", exc_info=True)

if __name__ == "__main__":
    scheduler = BlockingScheduler()
    
    # Schedule daily at configured time
    trigger = CronTrigger(hour=SEND_HOUR, minute=SEND_MINUTE)
    scheduler.add_job(run_daily_task, trigger)
    
    logger.info(f"Scheduler started. Will run daily at {SEND_HOUR:02d}:{SEND_MINUTE:02d}")
    logger.info("Press Ctrl+C to exit")
    
    try:
        scheduler.start()
    except (KeyboardInterrupt, SystemExit):
        logger.info("Scheduler stopped")
