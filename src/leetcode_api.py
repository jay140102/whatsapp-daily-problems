import requests
import logging
from typing import Dict, Optional
from .config import LEETCODE_URL, PROBLEM_DIFFICULTY, PROBLEM_TAGS

logger = logging.getLogger(__name__)

def fetch_question() -> Dict[str, str]:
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
                "difficulty": PROBLEM_DIFFICULTY,
                "tags": PROBLEM_TAGS
            }
        }
    }
    
    try:
        logger.info("Fetching question from LeetCode...")
        response = requests.post(LEETCODE_URL, json=query, timeout=10)
        
        if response.status_code == 200:
            data = response.json()['data']['randomQuestion']
            logger.info(f"Successfully fetched question: {data['title']}")
            return {
                "title": data['title'],
                "description": data['content'],
                "examples": data['exampleTestcases'],
                "slug": data['titleSlug'],
                "difficulty": data['difficulty']
            }
        else:
            logger.error(f"LeetCode API returned status code: {response.status_code}")
            return get_fallback_question()
    except Exception as e:
        logger.error(f"Error fetching question: {str(e)}")
        return get_fallback_question()

def get_fallback_question() -> Dict[str, str]:
    """Fallback question if API fails"""
    logger.info("Using fallback question")
    return {
        "title": "Two Sum",
        "description": "Given an array of integers nums and an integer target, return indices of the two numbers such that they add up to target.",
        "examples": "Input: nums = [2,7,11,15], target = 9\nOutput: [0,1]",
        "slug": "two-sum",
        "difficulty": "EASY"
    }
