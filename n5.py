
def lcs_subseq(a, b):
    n, m = len(a), len(b)
    dp = [[0]*(m+1) for _ in range(n+1)]
    for i in range(1, n+1):
        for j in range(1, m+1):
            if a[i-1] == b[j-1]:
                dp[i][j] = dp[i-1][j-1] + 1
            else:
                dp[i][j] = max(dp[i-1][j], dp[i][j-1])
    # восстановление
    i, j, out = n, m, []
    while i > 0 and j > 0:
        if a[i-1] == b[j-1]:
            out.append(a[i-1]); i -= 1; j -= 1
        elif dp[i-1][j] >= dp[i][j-1]:
            i -= 1
        else:
            j -= 1
    return dp[n][m], ''.join(reversed(out))

if __name__ == "__main__":
    typo = input("Введите слово с ошибкой: ").strip().lower()
    words = input("Введите список похожих слов через пробел: ").lower().split()
    best_word, best_len, best_sub = None, -1, ""
    for w in words:
        L, s = lcs_subseq(typo, w)
        print(f"{w}: LCS = {L}, подпоследовательность = '{s}'")
        if L > best_len:
            best_len, best_word, best_sub = L, w, s
    print(f"\nСамое похожее слово: {best_word} (LCS = {best_len}, '{best_sub}')")