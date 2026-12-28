class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        m = {}
        ans = []
        for i in range(len(nums)):
            first = nums[i]
            sec = target - first
            if sec in m:
                ans.append(i)
                ans.append(m[sec])
                break
            m[first] = i
        ans.sort()
        return ans
        