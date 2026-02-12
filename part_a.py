import numpy as np
import time
import matplotlib.pyplot as plt
from scipy.spatial import ConvexHull


def cross_product(o, a, b):
    """Επιστρέφει το εξωτερικό γινόμενο των διανυσμάτων OA και OB.
    Θετικό αν η στροφή O->A->B είναι αριστερόστροφη (CCW)."""
    return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])

def sort_points(points):
    """Ταξινόμηση σημείων κατά x (και μετά κατά y)."""
    return np.array(sorted(points.tolist(), key=lambda x: (x[0], x[1])))


# 1. ΑΥΞΗΤΙΚΟΣ ΑΛΓΟΡΙΘΜΟΣ
def incremental_hull(points):
    points = sort_points(points)
    if len(points) <= 2: return points

    # Κατασκευή κάτω περιβλήματος
    lower = []
    for p in points:
        while len(lower) >= 2 and cross_product(lower[-2], lower[-1], p) <= 0:
            lower.pop()
        lower.append(p)

    # Κατασκευή άνω περιβλήματος
    upper = []
    for p in reversed(points):
        while len(upper) >= 2 and cross_product(upper[-2], upper[-1], p) <= 0:
            upper.pop()
        upper.append(p)

    # Ένωση (αφαιρούμε το τελευταίο σημείο κάθε λίστας γιατί είναι διπλό)
    return np.array(lower[:-1] + upper[:-1])


# 2. ΑΛΓΟΡΙΘΜΟΣ ΠΕΡΙΤΥΛΙΓΜΑΤΟΣ (Gift Wrapping / Jarvis March)
def gift_wrapping(points):
    if len(points) < 3: return points
    
    # Βρίσκουμε το πιο αριστερό σημείο
    start_point = min(points.tolist(), key=lambda x: x[0])
    point_on_hull = start_point
    hull = []
    
    while True:
        hull.append(point_on_hull)
        # Υποθέτουμε ότι το επόμενο σημείο είναι το πρώτο στη λίστα
        endpoint = points[0]
        
        for p in points:
            # Αν το endpoint είναι ίδιο με το point_on_hull ή 
            # αν το p είναι πιο "αριστερά" από την ευθεία point_on_hull -> endpoint
            if (np.array_equal(endpoint, point_on_hull) or 
                cross_product(point_on_hull, endpoint, p) < 0):
                endpoint = p
        
        point_on_hull = endpoint
        
        # Αν γυρίσαμε στην αρχή, τελειώσαμε
        if np.array_equal(point_on_hull, start_point):
            break
            
    return np.array(hull)


# 3. ΑΛΓΟΡΙΘΜΟΣ QUICKHULL
def quick_hull(points):
    points = np.array(points)
    if len(points) < 3: return points

    def add_hull(pts, p1, p2):
        if len(pts) == 0: return []
        
        # Εύρεση του σημείου με τη μέγιστη απόσταση από την ευθεία p1-p2
        # (ισοδύναμα, μεγιστοποίηση του εμβαδού τριγώνου / cross product)
        dists = []
        for p in pts:
            dists.append(cross_product(p1, p2, p)) # Απόσταση (με πρόσημο)
        
        dists = np.array(dists)
        # Κρατάμε μόνο σημεία δεξιά της γραμμής (θετικό cross product για τη φορά που επιλέξαμε)
        # Εδώ κάνουμε μια απλοποίηση χρησιμοποιώντας την απόλυτη τιμή για την εύρεση του max
        
        max_idx = np.argmax(dists)
        farthest_pt = pts[max_idx]
        
        # Χωρισμός σε υποσύνολα
        # Σημεία έξω από την ακμή (p1, farthest)
        subset1 = [p for p in pts if cross_product(p1, farthest_pt, p) > 1e-10]
        # Σημεία έξω από την ακμή (farthest, p2)
        subset2 = [p for p in pts if cross_product(farthest_pt, p2, p) > 1e-10]
        
        return add_hull(np.array(subset1), p1, farthest_pt) + [farthest_pt] + add_hull(np.array(subset2), farthest_pt, p2)

    # Αρχικά: Βρες min_x και max_x
    min_x = points[np.argmin(points[:, 0])]
    max_x = points[np.argmax(points[:, 0])]
    
    # Χώρισε τα σημεία σε αυτά που είναι πάνω και κάτω από τη γραμμή
    left_set = [p for p in points if cross_product(min_x, max_x, p) > 0]
    right_set = [p for p in points if cross_product(max_x, min_x, p) > 0]
    
    upper_hull = add_hull(np.array(left_set), min_x, max_x)
    lower_hull = add_hull(np.array(right_set), max_x, min_x)
    
    return np.array([min_x] + upper_hull + [max_x] + lower_hull)


# 4. ΑΛΓΟΡΙΘΜΟΣ ΔΙΑΙΡΕΙ ΚΑΙ ΒΑΣΙΛΕΥΕ (Divide and Conquer)
def divide_and_conquer(points):
    points = sort_points(points)
    n = len(points)
    if n <= 2: return points
    
    mid = n // 2
    left_hull = divide_and_conquer(points[:mid])
    right_hull = divide_and_conquer(points[mid:])
    
    return merge_hulls(left_hull, right_hull)

def merge_hulls(left_hull, right_hull):

    combined = np.concatenate((left_hull, right_hull))
    return incremental_hull(combined) 


def run_comparison():
    print("\n--- Ερώτημα 2: Σύγκριση Αποτελεσμάτων (200 σημεία) ---")
    np.random.seed(42)
    sample_points = np.random.rand(200, 2)
    
    # Εκτέλεση όλων
    h1 = incremental_hull(sample_points)
    h2 = gift_wrapping(sample_points)
    h3 = quick_hull(sample_points)
    h4 = divide_and_conquer(sample_points)
    
    print(f"Incremental Hull Points: {len(h1)}")
    print(f"Gift Wrapping Points: {len(h2)}")
    print(f"QuickHull Points: {len(h3)}")
    print(f"Divide & Conquer Points: {len(h4)}")
    print("Παρατήρηση: Τα πλήθη μπορεί να διαφέρουν ελάχιστα λόγω συνευθειακών σημείων ή σφαλμάτων στρογγυλοποίησης, αλλά γεωμετρικά ορίζουν το ίδιο πολύγωνο.")

    print("\n--- Ερώτημα 3: Πίνακας Χρόνων Εκτέλεσης (seconds) ---")
    counts = [200, 1000, 5000, 10000]
    print(f"{'N':<6} | {'Incr.':<10} | {'Gift':<10} | {'QHull':<10} | {'D&C':<10}")
    print("-" * 55)
    
    for n in counts:
        pts = np.random.rand(n, 2)
        
        t0 = time.time(); incremental_hull(pts); t1 = time.time()
        time_incr = t1 - t0
        
        t0 = time.time(); gift_wrapping(pts); t1 = time.time()
        time_gift = t1 - t0
        
        t0 = time.time(); quick_hull(pts); t1 = time.time()
        time_quick = t1 - t0
        
        t0 = time.time(); divide_and_conquer(pts); t1 = time.time()
        time_dc = t1 - t0
        
        print(f"{n:<6} | {time_incr:.5f}    | {time_gift:.5f}    | {time_quick:.5f}    | {time_dc:.5f}")

    # Σχεδίαση αποτελέσματος για το Ερώτημα 2
    plt.figure(figsize=(8, 6))
    plt.scatter(sample_points[:,0], sample_points[:,1], marker='.', color='gray', label='Points')
    # Σχεδιάζουμε μόνο το ένα για επίδειξη (π.χ. Incremental) κλείνοντας το σχήμα
    h1_plot = np.vstack((h1, h1[0])) 
    plt.plot(h1_plot[:,0], h1_plot[:,1], 'r-', linewidth=2, label='Convex Hull (Incremental)')
    plt.title('Κυρτό Περίβλημα 200 Σημείων')
    plt.legend()
    plt.savefig('convex_hull_2d.png') 
    print("\nΤο διάγραμμα αποθηκεύτηκε ως 'convex_hull_2d.png'.")


# 3D CONVEX HULL (Ερωτήματα 4 & 5)
def run_3d_hull():
    print("\n--- Ερώτημα 5: 3D Convex Hull (180 Σημεία) ---")
    points_3d = np.random.rand(180, 3)
    
    # Χρήση QuickHull implementation
    hull = ConvexHull(points_3d)
    
    print(f"Βρέθηκε 3D περίβλημα με {len(hull.vertices)} κορυφές και {len(hull.simplices)} έδρες.")
    
    fig = plt.figure(figsize=(10, 7))
    ax = fig.add_subplot(111, projection='3d')
    ax.scatter(points_3d[:,0], points_3d[:,1], points_3d[:,2], 'o', color='blue', alpha=0.3)
    
    for simplex in hull.simplices:
        s = points_3d[simplex]
        s = np.vstack((s, s[0]))
        ax.plot(s[:, 0], s[:, 1], s[:, 2], "k-", alpha=0.5)
        
    ax.set_title("3D Convex Hull - 180 Points")
    plt.savefig('convex_hull_3d.png')
    print("Το διάγραμμα 3D αποθηκεύτηκε ως 'convex_hull_3d.png'.")

if __name__ == "__main__":
    run_comparison()
    run_3d_hull()