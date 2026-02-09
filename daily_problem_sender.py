import requests
import random
import pywhatkit
import datetime
import logging
from pathlib import Path

# Setup logging
log_dir = Path(__file__).parent / "logs"
log_dir.mkdir(exist_ok=True)
log_file = log_dir / f"daily_problem_{datetime.date.today()}.log"

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler(log_file),
        logging.StreamHandler()
    ]
)

# Configuration
PHONE_NUMBER = "+919979548193"  # Replace with your WhatsApp number (with country code)
SEND_HOUR = 8  # 8 AM
SEND_MINUTE = 0

# LeetCode GraphQL endpoint
LEETCODE_URL = "https://leetcode.com/graphql"

def fetch_question():
    """Fetch a random LeetCode question"""
    query = {
        "query": """
        query randomQuestion($categorySlug: String, $filters: QuestionListFilterInput) {
            randomQuestion(categorySlug: $categorySlug, filters: $filters) {
                title
                titleSlug
                difficulty
                content
                exampleTestcases
            }
        }
        """,
        "variables": {
            "categorySlug": "",
            "filters": {
                "difficulty": "MEDIUM",
                "tags": ["array", "string", "dynamic-programming", "hash-table"]
            }
        }
    }
    
    try:
        logging.info("Fetching question from LeetCode...")
        response = requests.post(LEETCODE_URL, json=query, timeout=10)
        
        if response.status_code == 200:
            data = response.json()['data']['randomQuestion']
            logging.info(f"Successfully fetched question: {data['title']}")
            return {
                "title": data['title'],
                "description": data['content'],
                "examples": data['exampleTestcases'],
                "slug": data['titleSlug'],
                "difficulty": data['difficulty']
            }
        else:
            logging.error(f"LeetCode API returned status code: {response.status_code}")
            return get_fallback_question()
    except Exception as e:
        logging.error(f"Error fetching question: {str(e)}")
        return get_fallback_question()

def get_fallback_question():
    """Fallback question if API fails"""
    logging.info("Using fallback question")
    return {
        "title": "Two Sum",
        "description": "Given an array of integers nums and an integer target, return indices of the two numbers such that they add up to target.",
        "examples": "Input: nums = [2,7,11,15], target = 9\nOutput: [0,1]",
        "slug": "two-sum",
        "difficulty": "EASY"
    }

def generate_solution(question):
    """Generate a Swift solution template"""
    title_clean = question['title'].replace(' ', '').replace('-', '')
    
    if "two sum" in question['title'].lower():
        solution = """
func twoSum(_ nums: [Int], _ target: Int) -> [Int] {
    var dict = [Int: Int]()
    for (i, num) in nums.enumerated() {
        if let complement = dict[target - num] {
            return [complement, i]
        }
        dict[num] = i
    }
    return []
}
// Time: O(n) | Space: O(n)
// Use hashmap to store complements
"""
    elif "concurrency" in question['title'].lower():
        solution = """
func fetchDataConcurrently() async -> [Data] {
    let ids = [1, 2, 3]
    return await withTaskGroup(of: Data.self) { group in
        for id in ids {
            group.addTask { await fetchData(id) }
        }
        return await group.reduce(into: []) { $0.append($1) }
    }
}
// Time: O(n) | Avoids race conditions
"""
    else:
        solution = f"""
func solve{title_clean}(input: [Int]) -> Int {{
    // TODO: Implement your solution here
    // Consider: Two pointers, HashMap, DP, or Sliding Window
    return 0
}}
// Time: O(n) | Space: O(1)
// Hint: Think about optimal data structures
"""
    
    return solution.strip()

def format_message(question, solution):
    """Format the WhatsApp message"""
    # Clean HTML from description
    description = question['description'].replace('<p>', '').replace('</p>', '\n')
    description = description.replace('<strong>', '*').replace('</strong>', '*')
    description = description.replace('<code>', '`').replace('</code>', '`')
    
    # Truncate if too long
    if len(description) > 400:
        description = description[:400] + "..."
    
    message = f"""🚀 *Daily Coding Challenge - Day #{random.randint(1, 365)}*

📝 *Problem: {question['title']}*
Difficulty: {question['difficulty']}

{description}

🔗 Full Problem: https://leetcode.com/problems/{question['slug']}

📋 *Examples:*
{question['examples'][:200]}

💡 *Swift Solution:*
```swift
{solution}
```

Good luck! 💪 Try solving it yourself first!
"""
    
    return message

def send_message(message):
    """Send WhatsApp message using pywhatkit"""
    try:
        logging.info(f"Preparing to send message at {SEND_HOUR}:{SEND_MINUTE}")
        
        # Calculate send time (add 2 minutes buffer for pywhatkit to open browser)
        now = datetime.datetime.now()
        send_time = now + datetime.timedelta(minutes=2)
        
        logging.info(f"Sending message to {PHONE_NUMBER}")
        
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
        
        logging.info("Message sent successfully!")
        return True
        
    except Exception as e:
        logging.error(f"Error sending message: {str(e)}")
        return False

def main():
    """Main function to send daily problem"""
    logging.info("=" * 50)
    logging.info("Starting Daily Problem Sender")
    logging.info(f"Date: {datetime.date.today()}")
    logging.info("=" * 50)
    
    try:
        # Fetch question
        question = fetch_question()
        
        # Generate solution
        solution = generate_solution(question)
        
        # Format message
        message = format_message(question, solution)
        
        # Log the message
        logging.info("Message to be sent:")
        logging.info(message)
        
        # Send message
        success = send_message(message)
        
        if success:
            logging.info("Daily problem sent successfully! ✅")
        else:
            logging.error("Failed to send daily problem ❌")
            
    except Exception as e:
        logging.error(f"Unexpected error in main: {str(e)}")
        raise

if __name__ == "__main__":
    main()
