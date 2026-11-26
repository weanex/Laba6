
COINS = [1, 3, 4, 10, 50, 100]

def greedy_atm(n):
    res = {}
    for c in sorted(COINS, reverse=True):
        if n >= c:
            res[c] = n // c
            n %= c
    return res if n == 0 else None

def dp_atm(n):
    INF = 10**9
    dp = [INF]*(n+1)
    prev = [-1]*(n+1)
    dp[0] = 0
    for s in range(1, n+1):
        for c in COINS:
            if c <= s and dp[s-c] + 1 < dp[s]:
                dp[s] = dp[s-c] + 1
                prev[s] = c
    if dp[n] == INF:
        return None
    res = {}
    s = n
    while s > 0:
        c = prev[s]
        res[c] = res.get(c, 0) + 1
        s -= c
    return res

if __name__ == "__main__":
    n = int(input("Сумма: "))
    g = greedy_atm(n)
    d = dp_atm(n)
    print("Жадный:", g, "всего:", sum(g.values()) if g else "—")
    print("ДП:    ", d, "всего:", sum(d.values()) if d else "—")