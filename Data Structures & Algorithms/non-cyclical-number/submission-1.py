def get_digits(n:int) -> list[int]:
    if not n:
        return [0]
    
    n_digits = 0
    while n >= 10**n_digits:
        n_digits += 1

    return [n // 10**i % 10 for i in range(n_digits)]


class Solution:
    def isHappy(self, n: int) -> bool:
        num = n
        square = lambda x: x**2
        digits = get_digits(num)

        visited = set()

        while True:
            # update
            num = sum(map(square, digits))
            digits = get_digits(num)

            if num == 1:
                return True
            elif num in visited:
                return False
            else:
                visited.add(num)
        