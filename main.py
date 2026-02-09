#!/usr/bin/env python3
"""
WhatsApp Daily Problem Sender - Main Application
Sends daily coding problems with solutions to WhatsApp
"""

import sys
import logging
import datetime
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent))

from src.config import LOG_DIR, LOG_LEVEL
from src.leetcode_api import fetch_question
from src.solution_generator import generate_solution
from src.message_formatter import format_message
from src.whatsapp_sender import send_message

# Setup logging
log_file = LOG_DIR / f"daily_problem_{datetime.date.today()}.log"

logging.basicConfig(
    level=getattr(logging, LOG_LEVEL),
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler(log_file, encoding='utf-8'),
        logging.StreamHandler(sys.stdout)
    ]
)

logger = logging.getLogger(__name__)

def main():
    """Main function to send daily problem"""
    logger.info("=" * 50)
    logger.info("Starting Daily Problem Sender")
    logger.info(f"Date: {datetime.date.today()}")
    logger.info("=" * 50)
    
    try:
        # Fetch question
        question = fetch_question()
        
        # Generate solution
        solution = generate_solution(question)
        
        # Format message
        message = format_message(question, solution)
        
        # Log the message (safe for console)
        logger.info("Message prepared successfully")
        logger.info(f"Problem: {question['title']}")
        logger.info(f"Difficulty: {question['difficulty']}")
        
        # Send message
        success = send_message(message)
        
        if success:
            logger.info("Daily problem sent successfully!")
            return 0
        else:
            logger.error("Failed to send daily problem")
            return 1
            
    except Exception as e:
        logger.error(f"Unexpected error in main: {str(e)}", exc_info=True)
        return 1

if __name__ == "__main__":
    sys.exit(main())
