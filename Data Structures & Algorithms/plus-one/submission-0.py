class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        last = digits[-1]

        if digits == [9]:
            return [1, 0]

        if last == 9:
            # must change before
            d = self.plusOne(digits[:-1])
            d.append(0)
            return d
        else:
            # simple +1
            d = digits
            d[-1] = last + 1
            return d