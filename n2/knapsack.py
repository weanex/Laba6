
import itertools, time, random
import matplotlib.pyplot as plt

#1. Полный перебор O(2^n * n) 
def brute_force(items, cap):
    n = len(items)
    best_val, best_set = 0, []
    for mask in range(1 << n):
        w = v = 0
        cur = []
        for i in range(n):
            if mask & (1 << i):
                w += items[i][0]; v += items[i][1]; cur.append(i)
        if w <= cap and v > best_val:
            best_val, best_set = v, cur
    return best_val, best_set

#  2. Жадный O(n log n) 
def greedy(items, cap):
    idx = sorted(range(len(items)), key=lambda i: items[i][1]/items[i][0], reverse=True)
    w = v = 0; chosen = []
    for i in idx:
        if w + items[i][0] <= cap:
            w += items[i][0]; v += items[i][1]; chosen.append(i)
    return v, chosen

#  3. ДП O(n * cap) 
def dp_knapsack(items, cap):
    n = len(items)
    dp = [[0]*(cap+1) for _ in range(n+1)]
    for i in range(1, n+1):
        wi, vi = items[i-1]
        for w in range(cap+1):
            dp[i][w] = dp[i-1][w]
            if w >= wi:
                dp[i][w] = max(dp[i][w], dp[i-1][w-wi] + vi)
    # восстановление
    w = cap; chosen = []
    for i in range(n, 0, -1):
        if dp[i][w] != dp[i-1][w]:
            chosen.append(i-1); w -= items[i-1][0]
    return dp[n][cap], chosen[::-1]

if __name__ == "__main__":
    items = [(1,8),(1,8),(3,9),(2,5),(2,6)]
    cap = 6
    print("Полный перебор:", brute_force(items, cap))
    print("Жадный:       ", greedy(items, cap))
    print("ДП:           ", dp_knapsack(items, cap))

    # Примеры 
    # Жадный ОПТИМАЛЕН:
    #   items=[(1,1),(2,3),(3,4)], cap=3 -> жадный даёт {3,4}=4, оптимум тоже 4
    # Жадный НЕ ОПТИМАЛЕН:
    #   items=[(1,1),(3,5),(3,5)], cap=6 -> жадный берёт (3,5)+(3,5)=10 (оптимум)
    #   Классика: items=[(1,2),(3,3),(4,5)], cap=4
    #     жадный по цене/весу: (1,2) -> (3,3) не влезает -> (4,5)? нет, вес 1+4>4
    #     => берёт только (1,2), а оптимум = (4,5)=5
    print("\nКонтрпример жадного:", greedy([(1,2),(3,3),(4,5)], 4))  # (2,[0])