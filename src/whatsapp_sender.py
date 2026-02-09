import logging
import datetime
import pywhatkit
from .config import PHONE_NUMBER

logger = logging.getLogger(__name__)

def send_message(message: str) -> bool:
    """Send WhatsApp message using pywhatkit"""
    try:
        # Calculate send time (add 2 minutes buffer for pywhatkit to open browser)
        now = datetime.datetime.now()
        send_time = now + datetime.timedelta(minutes=2)
        
        logger.info(f"Sending message to {PHONE_NUMBER}")
        logger.info(f"Scheduled send time: {send_time.hour}:{send_time.minute}")
        
        # Send message
        pywhatkit.sendwhatmsg(
            PHONE_NUMBER,
            message,
            send_time.hour,
            send_time.minute,
            wait_time=20,  # Wait 20 seconds for WhatsApp Web to load
            tab_close=True,  # Close tab after sending
            close_time=5  # Close after 5 seconds
        )
        
        logger.info("Message sent successfully!")
        return True
        
    except Exception as e:
        logger.error(f"Error sending message: {str(e)}")
        return False
