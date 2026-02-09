import random
from typing import Dict

def format_message(question: Dict[str, str], solution: str) -> str:
    """Format the WhatsApp message"""
    # Clean HTML from description
    description = question['description'].replace('<p>', '').replace('</p>', '\n')
    description = description.replace('<strong>', '*').replace('</strong>', '*')
    description = description.replace('<code>', '`').replace('</code>', '`')
    description = description.replace('<ul>', '\n').replace('</ul>', '')
    description = description.replace('<li>', '- ').replace('</li>', '\n')
    
    # Truncate if too long
    if len(description) > 400:
        description = description[:400] + "..."
    
    # Use ASCII-safe emojis and formatting
    message = f"""Daily Coding Challenge - Day #{random.randint(1, 365)}

Problem: {question['title']}
Difficulty: {question['difficulty']}

{description}

Full Problem: https://leetcode.com/problems/{question['slug']}

Examples:
{question['examples'][:200]}

Swift Solution:
{solution}

Good luck! Try solving it yourself first!
"""
    
    return message
