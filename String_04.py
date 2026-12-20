# Find the Index of the First Occurrence in a String
# LeetCode 28

class Solution(object):
    def strStr(self, haystack, needle):
        n, m = len(haystack), len(needle)

        # Step 1: If needle is longer than haystack
        if m > n:
            return -1

        # Step 2: Check every possible starting position
        for i in range(n - m + 1):
            j = 0

            # Step 3: Compare characters one by one
            while j < m and haystack[i + j] == needle[j]:
                j += 1

            # Step 4: If all characters match
            if j == m:
                return i

        # Step 5: Needle was not found
        return -1


# Example
haystack = "sadbutsad"
needle = "sad"

solution = Solution()
result = solution.strStr(haystack, needle)

print("First occurrence index:", result)