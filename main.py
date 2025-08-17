def count_ways(n, max_coin):
    if n==0:
        return 1
    if n < 0 or max_coin <= 0:
        return 0
    return count_ways(n - max_coin, max_coin) + count_ways(n, max_coin - 1)

def ways_to_divide_money(n):
    return count_ways(n, n)

money = 5
print("Ways to divide", money,  ways_to_divide_money(money))

def count_ways(n, max_coin, memo=None):
    if memo is None:
        memo = {}

    if n == 0:
        return 1
    if n<0 or max_coin==0:
        return 0
    