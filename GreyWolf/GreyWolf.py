import numpy as np

def calculate_budget_score(allocations, min_needs, salary, priority_weights):
    total_allocated = np.sum(allocations)
    savings = salary - total_allocated
    
    underfund_penalty = 0
    for i in range(len(allocations)):
        if allocations[i] < min_needs[i]:
            shortage = min_needs[i] - allocations[i]
            underfund_penalty += shortage * priority_weights[i]
            
    overspend_penalty = 0
    if total_allocated > salary:
        overspend_penalty = (total_allocated - salary) * 10.0
        
    fitness = -savings + underfund_penalty + overspend_penalty
    return fitness, savings, underfund_penalty, overspend_penalty

def gwo_budget_optimizer(num_categories, min_needs, salary, priority_weights, num_wolves=30, max_iter=100):
    alpha_pos = np.zeros(num_categories)
    alpha_score = float("inf")
    
    beta_pos = np.zeros(num_categories)
    beta_score = float("inf")
    
    delta_pos = np.zeros(num_categories)
    delta_score = float("inf")
    
    positions = np.random.uniform(0, salary, (num_wolves, num_categories))
    
    for iter_num in range(max_iter):
        for i in range(num_wolves):
            positions[i] = np.clip(positions[i], 0, salary)
            rounded_pos = np.round(positions[i])
            fitness, _, _, _ = calculate_budget_score(rounded_pos, min_needs, salary, priority_weights)
            
            if fitness < alpha_score:
                if not np.array_equal(rounded_pos, np.round(alpha_pos)):
                    delta_score, delta_pos = beta_score, beta_pos.copy()
                    beta_score, beta_pos = alpha_score, alpha_pos.copy()
                alpha_score, alpha_pos = fitness, positions[i].copy()
            elif fitness < beta_score and not np.array_equal(rounded_pos, np.round(alpha_pos)):
                if not np.array_equal(rounded_pos, np.round(beta_pos)):
                    delta_score, delta_pos = beta_score, beta_pos.copy()
                beta_score, beta_pos = fitness, positions[i].copy()
            elif fitness < delta_score and not np.array_equal(rounded_pos, np.round(alpha_pos)) and not np.array_equal(rounded_pos, np.round(beta_pos)):
                delta_score, delta_pos = fitness, positions[i].copy()
                
        a = 2 - iter_num * (2 / max_iter)
        
        for i in range(num_wolves):
            for j in range(num_categories):
                r1, r2 = np.random.random(), np.random.random()
                A1 = 2 * a * r1 - a
                C1 = 2 * r2
                D_alpha = abs(C1 * alpha_pos[j] - positions[i][j])
                X1 = alpha_pos[j] - A1 * D_alpha
                
                r1, r2 = np.random.random(), np.random.random()
                A2 = 2 * a * r1 - a
                C2 = 2 * r2
                D_beta = abs(C2 * beta_pos[j] - positions[i][j])
                X2 = beta_pos[j] - A2 * D_beta
                
                r1, r2 = np.random.random(), np.random.random()
                A3 = 2 * a * r1 - a
                C3 = 2 * r2
                D_delta = abs(C3 * delta_pos[j] - positions[i][j])
                X3 = delta_pos[j] - A3 * D_delta
                
                positions[i][j] = (X1 + X2 + X3) / 3.0

    return np.round(alpha_pos), np.round(beta_pos), np.round(delta_pos)

def print_plan(title, plan, categories, min_needs, salary, priority_weights):
    _, savings, u_pen, o_pen = calculate_budget_score(plan, min_needs, salary, priority_weights)
    print("\n============================================================")
    print(f"  {title}")
    print("============================================================")
    for i in range(len(categories)):
        print(f"Category: {categories[i]:<16} | Min Needed: ₹{int(min_needs[i]):<7} | Allocated: ₹{int(plan[i])}")
    print("------------------------------------------------------------")
    print(f"Total Expenses      : ₹{int(np.sum(plan))}")
    print(f"Underfund Penalty   : ₹{u_pen:.2f}")
    print(f"Overspend Penalty   : ₹{o_pen:.2f}")
    print(f"NET SAVINGS         : ₹{int(savings)}")
    print("============================================================")

def main():
    print("=== GWO Monthly Budget & Expense Splitter ===")
    salary = float(input("Enter your total monthly income (₹): "))
    num_categories = int(input("Enter number of expense categories (e.g., Rent, Food, Travel): "))
    
    categories = []
    min_needs = []
    priority_weights = []
    
    for i in range(num_categories):
        print(f"\n--- Category {i+1} ---")
        name = input("Category Name: ")
        need = float(input(f"Minimum monthly amount needed for {name} (₹): "))
        weight = float(input(f"Penalty multiplier if {name} is underfunded (e.g., 5 for Rent, 2 for Fun): "))
        
        categories.append(name)
        min_needs.append(need)
        priority_weights.append(weight)
        
    print("\nRunning Grey Wolf Optimizer...")
    alpha_plan, beta_plan, delta_plan = gwo_budget_optimizer(num_categories, min_needs, salary, priority_weights)
    
    print_plan("1ST BEST SOLUTION (ALPHA WOLF)", alpha_plan, categories, min_needs, salary, priority_weights)
    print_plan("2ND BEST SOLUTION (BETA WOLF)", beta_plan, categories, min_needs, salary, priority_weights)
    print_plan("3RD BEST SOLUTION (DELTA WOLF)", delta_plan, categories, min_needs, salary, priority_weights)

if __name__ == "__main__":
    main()
