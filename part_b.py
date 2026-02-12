from scipy.optimize import linprog

def solve_lp():
    # Αντικειμενική συνάρτηση: max(-5x1 + 12x2) => min(5x1 - 12x2)
    c = [5, -12] 
    
    # Περιορισμοί (μορφή Ax <= b)
    # x1 - 3x2 >= -3   -> -x1 + 3x2 <= 3
    # 6x1 + x2 >= 8    -> -6x1 - x2 <= -8
    # -2x1 + 7x2 <= 25 -> -2x1 + 7x2 <= 25
    # -x1 + 8x2 <= 31  -> -x1 + 8x2 <= 31
    # x1 - x2 >= 12    -> -x1 + x2 <= -12
    # -x1 + 6x2 >= -2  ->  x1 - 6x2 <= 2
    # -3x1 + 12x2 >= 6 ->  3x1 - 12x2 <= -6
    
    A = [
        [-1, 3], [-6, -1], [-2, 7], [-1, 8], 
        [-1, 1], [1, -6], [3, -12]
    ]
    b = [3, -8, 25, 31, -12, 2, -6]
    
    # Όρια x1, x2 >= 0
    x_bounds = (0, None)
    
    res = linprog(c, A_ub=A, b_ub=b, bounds=[x_bounds, x_bounds], method='highs')
    
    if res.success:
        print("\n--- Λύση Γραμμικού Προγραμματισμού ---")
        print(f"Βέλτιστα x1, x2: {res.x}")
        print(f"Μέγιστη τιμή (-5x1 + 12x2): {-res.fun}") # Αντιστρέφουμε ξανά το πρόσημο
    else:
        print("Δεν βρέθηκε λύση (Infeasible or Unbounded)")

solve_lp()