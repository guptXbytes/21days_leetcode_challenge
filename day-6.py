class Solution:
    def reverse(self, x: int) -> int:
        sign = -1 if x < 0 else 1
        x = abs(x)

        reversed_number = 0
        limit = 2**31 if sign == -1 else 2**31 - 1

        while x > 0:
            last_digit = x % 10

            if (reversed_number > limit // 10 or
                (reversed_number == limit // 10 and last_digit > limit % 10)):
                return 0

            reversed_number = reversed_number * 10 + last_digit
            x //= 10

        return sign * reversed_number