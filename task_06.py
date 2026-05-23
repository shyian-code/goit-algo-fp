items = {
    "pizza": {"cost": 50, "calories": 300},
    "hamburger": {"cost": 40, "calories": 250},
    "hot-dog": {"cost": 30, "calories": 200},
    "pepsi": {"cost": 10, "calories": 100},
    "cola": {"cost": 15, "calories": 220},
    "potato": {"cost": 25, "calories": 350}
}

def greedy_algorithm(items, budget):
    sorted_items = sorted(items.items(), key=lambda x: x[1]['calories'] / x[1]['cost'], reverse=True)
    selected = []
    total_cost, total_cal = 0, 0
    
    for name, info in sorted_items:
        if total_cost + info['cost'] <= budget:
            selected.append(name)
            total_cost += info['cost']
            total_cal += info['calories']
    return selected, total_cal, total_cost

def dynamic_programming(items, budget):
    names = list(items.keys())
    costs = [items[n]['cost'] for n in names]
    calories = [items[n]['calories'] for n in names]
    n = len(items)
    
    K = [[0] * (budget + 1) for _ in range(n + 1)]
    
    for i in range(1, n + 1):
        for w in range(1, budget + 1):
            if costs[i-1] <= w:
                K[i][w] = max(calories[i-1] + K[i-1][w-costs[i-1]], K[i-1][w])
            else:
                K[i][w] = K[i-1][w]
                
    res = K[n][budget]
    w = budget
    selected = []
    
    for i in range(n, 0, -1):
        if res <= 0: break
        if res != K[i-1][w]:
            selected.append(names[i-1])
            res -= calories[i-1]
            w -= costs[i-1]
            
    selected.reverse()
    total_cost = sum(items[item]['cost'] for item in selected)
    return selected, K[n][budget], total_cost

if __name__ == "__main__":
    budget = 100
    g_items, g_cal, g_cost = greedy_algorithm(items, budget)
    d_items, d_cal, d_cost = dynamic_programming(items, budget)
    
    print(f"Жадібний: {g_items} | Кал: {g_cal} | Вартість: {g_cost}")
    print(f"DP: {d_items} | Кал: {d_cal} | Вартість: {d_cost}")