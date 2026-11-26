
import random
import matplotlib.pyplot as plt

def first_fit(items):
    bins = []
    for x in items:
        for b in bins:
            if b + x <= 1.0 + 1e-9:
                b += x; break
        else:
            bins.append(x)
    return bins

def best_fit(items):
    bins = []
    for x in items:
        best_i, best_rem = -1, 2.0
        for i, b in enumerate(bins):
            rem = 1.0 - (b + x)
            if rem >= -1e-9 and rem < best_rem:
                best_rem, best_i = rem, i
        if best_i >= 0:
            bins[best_i] += x
        else:
            bins.append(x)
    return bins

def worst_fit(items):
    bins = []
    for x in items:
        best_i, best_rem = -1, -1.0
        for i, b in enumerate(bins):
            rem = 1.0 - (b + x)
            if rem >= -1e-9 and rem > best_rem:
                best_rem, best_i = rem, i
        if best_i >= 0:
            bins[best_i] += x
        else:
            bins.append(x)
    return bins

def next_fit(items):

    bins = []
    cur = 0.0
    for x in items:
        if cur + x <= 1.0 + 1e-9:
            cur += x
        else:
            bins.append(cur); cur = x
    if cur > 0:
        bins.append(cur)
    return bins

if __name__ == "__main__":
   
    demo = [0.5, 0.7, 0.3, 0.9, 0.6, 0.8, 0.1, 0.4, 0.2, 0.5]
    print("Демо:")
    print(" First fit    :", len(first_fit(demo)), first_fit(demo))
    print(" Best fit     :", len(best_fit(demo)), best_fit(demo))
    print(" Worst fit    :", len(worst_fit(demo)), worst_fit(demo))
    print(" Next fit     :", len(next_fit(demo)), next_fit(demo))

    random.seed(42)
    sizes = [50, 100, 200, 500]
    results = {"First": [], "Best": [], "Worst": [], "Next": []}
    for n in sizes:
        items = [round(random.uniform(0.1, 0.9), 2) for _ in range(n)]
        results["First"].append(len(first_fit(items)))
        results["Best"].append(len(best_fit(items)))
        results["Worst"].append(len(worst_fit(items)))
        results["Next"].append(len(next_fit(items)))
        print(f"n={n}: First={results['First'][-1]}, Best={results['Best'][-1]}, "
              f"Worst={results['Worst'][-1]}, Next={results['Next'][-1]}")

    plt.figure(figsize=(8,5))
    for k, v in results.items():
        plt.plot(sizes, v, marker='o', label=k)
    plt.xlabel('n'); plt.ylabel('Число ящиков')
    plt.title('Сравнение жадных стратегий упаковки')
    plt.legend(); plt.grid(True); plt.tight_layout()
    plt.savefig('bins.png', dpi=150); plt.show()