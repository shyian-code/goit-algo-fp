import random
import matplotlib.pyplot as plt

def monte_carlo_simulation(num_throws=100000):
    counts = {i: 0 for i in range(2, 13)}
    for _ in range(num_throws):
        counts[random.randint(1, 6) + random.randint(1, 6)] += 1
    return {k: (v / num_throws) * 100 for k, v in counts.items()}

def analytical_probs():
    return {2: 2.78, 3: 5.56, 4: 8.33, 5: 11.11, 6: 13.89, 7: 16.67,
            8: 13.89, 9: 11.11, 10: 8.33, 11: 5.56, 12: 2.78}

if __name__ == "__main__":
    mc_probs = monte_carlo_simulation(100000)
    an_probs = analytical_probs()
    
    sums = list(range(2, 13))
    mc_values = [mc_probs[s] for s in sums]
    an_values = [an_probs[s] for s in sums]
    
    print(f"{'Сума':<10} | {'Монте-Карло (%)':<20} | {'Аналітична (%)':<20}")
    for s in sums:
        print(f"{s:<10} | {mc_probs[s]:<20.2f} | {an_probs[s]:<20.2f}")
        
    x = range(len(sums))
    width = 0.35
    
    fig, ax = plt.subplots(figsize=(10, 6))
    ax.bar([p - width/2 for p in x], mc_values, width, label='Монте-Карло', color='skyblue')
    ax.bar([p + width/2 for p in x], an_values, width, label='Аналітична', color='orange')
    
    ax.set_xlabel('Сума')
    ax.set_ylabel('Ймовірність (%)')
    ax.set_xticks(x)
    ax.set_xticklabels(sums)
    ax.legend()
    plt.show()