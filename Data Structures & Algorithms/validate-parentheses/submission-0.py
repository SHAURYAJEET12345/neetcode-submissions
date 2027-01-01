class Solution:
    def isValid(self, s: str) -> bool:
        list1 = []
        dict1 = {")":"(", "]":"[", "}":"{"}
        for ch in s:
            if ch in dict1:
                if not list1 or list1[-1] != dict1[ch]:
                    return False
                list1.pop()
            else:
                list1.append(ch)
        return len(list1) == 0
        