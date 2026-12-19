# Delete Columns to Make Sorted
# LeetCode 944

class Solution(object):
    def minDeletionSize(self, strs):
        delete_count = 0

        num_rows = len(strs)
        num_cols = len(strs[0])

        # Step 1: Check each column
        for i in range(num_cols):

            # Step 2: Compare adjacent rows
            for j in range(num_rows - 1):

                # Step 3: Check whether the column is unsorted
                if strs[j][i] > strs[j + 1][i]:
                    delete_count += 1
                    break

        # Step 4: Return the number of columns to delete
        return delete_count


# Example
strs = ["cba", "daf", "ghi"]

solution = Solution()
result = solution.minDeletionSize(strs)

print("Minimum columns to delete:", result)