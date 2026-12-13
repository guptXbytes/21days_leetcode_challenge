class Solution:
    def twoOutOfThree(self, nums1: list[int], nums2: list[int], nums3: list[int]) -> list[int]:
        s1, s2, s3 = set(nums1), set(nums2), set(nums3)
        
        # Find common elements in every pair of sets, then combine them
        return list((s1 & s2) | (s2 & s3) | (s1 & s3))
