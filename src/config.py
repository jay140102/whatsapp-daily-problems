import os
from pathlib import Path

# WhatsApp Configuration
PHONE_NUMBER = os.getenv("WHATSAPP_PHONE", "+919979548193")

# Schedule Configuration
SEND_HOUR = int(os.getenv("SEND_HOUR", "8"))
SEND_MINUTE = int(os.getenv("SEND_MINUTE", "0"))

# LeetCode API
LEETCODE_URL = "https://leetcode.com/graphql"

# Problem Configuration
PROBLEM_DIFFICULTY = os.getenv("PROBLEM_DIFFICULTY", "MEDIUM")  # EASY, MEDIUM, HARD
PROBLEM_TAGS = os.getenv("PROBLEM_TAGS", "array,string,dynamic-programming,hash-table").split(",")

# Paths
BASE_DIR = Path(__file__).parent.parent
LOG_DIR = BASE_DIR / "logs"
LOG_DIR.mkdir(exist_ok=True)

# Logging Configuration
LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")
