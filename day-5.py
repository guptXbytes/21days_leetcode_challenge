class Solution:
    def reverse(self, x: int) -> int:
        reversed_number = ""
        while (x > 0):
            last_digit = x % 10
            reversed_number  += str(last_digit)
            x = x // 10     
        return int(reversed_number or 0)   