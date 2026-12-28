class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        n = len(nums)
        if n == 0:
            return 0

        count = 0
        prefix_sum = [0] * n

        prefix_sum[0] = nums[0]
        for i in range(1, n):
            prefix_sum[i] = prefix_sum[i - 1] + nums[i]

        m = {}  # prefix_sum -> frequency
        for j in range(n):
            if prefix_sum[j] == k:
                count += 1

            val = prefix_sum[j] - k
            if val in m:
                count += m[val]

            m[prefix_sum[j]] = m.get(prefix_sum[j], 0) + 1

        return count