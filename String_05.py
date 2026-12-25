# Repeated Substring Pattern
# LeetCode 459

class Solution:
    def repeatedSubstringPattern(self, s):
        n = len(s)

        # Step 1: Check possible substring lengths
        for l in range(1, n // 2 + 1):

            # Step 2: Check whether n is divisible by l
            if n % l == 0:

                # Step 3: Extract the substring
                substring = s[:l]

                # Step 4: Repeat the substring and compare
                if substring * (n // l) == s:
                    return True

        # Step 5: No repeated substring pattern found
        return False


# Example
s = "abab"

solution = Solution()
result = solution.repeatedSubstringPattern(s)

print("Is repeated substring pattern?", result)