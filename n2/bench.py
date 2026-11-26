
import time, random
from knapsack import brute_force, greedy, dp_knapsack
import matplotlib.pyplot as plt

def gen(n, cap=50):
    return [(random.randint(1,10), random.randint(1,20)) for _ in range(n)], cap

ns_brute = list(range(4, 19))      # 2^n — быстро растёт
ns_poly  = list(range(5, 201, 5))
t_brute, t_greedy, t_dp = [], [], []

for n in ns_brute:
    it, c = gen(n)
    t0=time.perf_counter(); brute_force(it,c); t_brute.append(time.perf_counter()-t0)

for n in ns_poly:
    it, c = gen(n)
    t0=time.perf_counter(); greedy(it,c); t_greedy.append(time.perf_counter()-t0)
    t0=time.perf_counter(); dp_knapsack(it,c); t_dp.append(time.perf_counter()-t0)

plt.figure(figsize=(8,5))
plt.plot(ns_brute, t_brute, 'r-o', label='Перебор O(2^n·n)')
plt.plot(ns_poly, t_greedy, 'g-s', label='Жадный O(n log n)')
plt.plot(ns_poly, t_dp, 'b-^', label='ДП O(n·W)')
plt.xlabel('n (кол-во предметов)'); plt.ylabel('время, с')
plt.yscale('log'); plt.legend(); plt.grid(True)
plt.title('Рост времени выполнения'); plt.tight_layout()
plt.savefig('knapsack_times.png', dpi=150); plt.show()