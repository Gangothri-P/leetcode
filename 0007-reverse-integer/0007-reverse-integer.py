import math
class Solution(object):

    def reverse(self, x):
        INT_MAX = 2**31 - 1  # 2147483647

        sign = -1 if x < 0 else 1
        x = abs(x)
        rev = 0

        while x != 0:
            pop = x % 10
            x //= 10

            # Check overflow against positive limit (2147483647 for +, 2147483648 for -)
            if rev > INT_MAX // 10 or (
                rev == INT_MAX // 10 and pop > (7 if sign == 1 else 8)
            ):
                return 0

            rev = rev * 10 + pop

        return sign * rev

