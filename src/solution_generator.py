from typing import Dict

def generate_solution(question: Dict[str, str]) -> str:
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
