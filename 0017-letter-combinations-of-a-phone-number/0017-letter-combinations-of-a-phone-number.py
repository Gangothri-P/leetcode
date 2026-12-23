class Solution(object):
    def letterCombinations(self, digits):
        if not digits:
            return []
        
        phone_map = {
            "2": "abc",
            "3": "def",
            "4": "ghi",
            "5": "jkl",
            "6": "mno",
            "7": "pqrs",
            "8": "tuv",
            "9": "wxyz"
        }
        
        combinations = []
        
        def backtrack(index, path):
            # If the current path length matches digits length, we found a valid combination
            if len(path) == len(digits):
                combinations.append("".join(path))
                return
            
            # Get the letters that the current digit maps to, and loop through them
            possible_letters = phone_map[digits[index]]
            for letter in possible_letters:
                path.append(letter)
                backtrack(index + 1, path)
                path.pop()  # Backtrack by removing the letter before trying the next one
                
        backtrack(0, [])
        return combinations
