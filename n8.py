
from collections import defaultdict

DENOMS = [100, 50, 10, 4, 3, 1]

def solve_limited(target, stock):
   
    INF = 10**9
    dp = [INF]*(target+1)
    choice = [None]*(target+1)
    dp[0] = 0
    for c in DENOMS:
        cnt = stock.get(c, 0)
        if cnt == 0:
            continue
        # 0/1-развёртка: cnt копий монеты c
        for _ in range(cnt):
            for s in range(target, c-1, -1):
                if dp[s-c] + 1 < dp[s]:
                    dp[s] = dp[s-c] + 1
                    choice[s] = c
    if dp[target] == INF:
        return None

    return dp[target], choice

def brute_limited(target, stock):
    """Точный перебор (для небольших запасов)."""
    denoms = [d for d in DENOMS if stock.get(d, 0) > 0]
    best = None
    def rec(i, rem, used):
        nonlocal best
        if rem == 0:
            if best is None or sum(used.values()) < sum(best.values()):
                best = dict(used)
            return
        if i == len(denoms):
            return
        d = denoms[i]
        maxk = min(stock[d], rem // d)
        for k in range(maxk, -1, -1):
            if k:
                used[d] = k
            rec(i+1, rem - k*d, used)
            if k:
                del used[d]
    rec(0, target, {})
    return best

def main():
    k = int(input("Количество клиентов: "))
    requests = [int(input(f"Сумма клиента {i+1}: ")) for i in range(k)]
    print("Введите начальное количество купюр/монет (номинал: кол-во), пустая строка — конец:")
    stock = defaultdict(int)
    while True:
        line = input().strip()
        if not line:
            break
        d, c = map(int, line.split(':'))
        stock[d] += c

    for i, req in enumerate(requests, 1):
        res = brute_limited(req, stock)
        if res is None:
            print(f"Клиент {i}: сумму {req} выдать невозможно (нехватка купюр)")
            continue
        print(f"Клиент {i}: {req} = " + " + ".join(f"{d}*{n}" for d, n in sorted(res.items(), reverse=True)))
        for d, n in res.items():
            stock[d] -= n
        print("  Остаток:", dict(sorted(stock.items(), reverse=True)))

if __name__ == "__main__":
    main()