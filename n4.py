
def lcsubstr(a, b):
    n, m = len(a), len(b)
    dp = [[0]*(m+1) for _ in range(n+1)]
    best = 0
    for i in range(1, n+1):
        for j in range(1, m+1):
            if a[i-1] == b[j-1]:
                dp[i][j] = dp[i-1][j-1] + 1
                best = max(best, dp[i][j])
    return best

if __name__ == "__main__":
    typo = input("Введите слово с ошибкой: ").strip().lower()
    words = input("Введите список похожих слов через пробел: ").lower().split()
    best_word, best_len = None, -1
    for w in words:
        L = lcsubstr(typo, w)
        print(f"{w}: LCS-substr = {L}")
        if L > best_len:
            best_len, best_word = L, w
    print(f"\nСамое похожее слово: {best_word} (общая подстрока длины {best_len})")