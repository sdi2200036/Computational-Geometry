import numpy as np
import matplotlib.pyplot as plt





class Node:
    def __init__(self, is_leaf=False, point=None, split_value=None, axis=None, left=None, right=None):
        self.is_leaf = is_leaf
        self.point = point          # Γεμίζει μόνο στα φύλλα
        self.split_value = split_value # Γεμίζει μόνο στους εσωτερικούς
        self.axis = axis            # 0 για x, 1 για y (στους εσωτερικούς)
        self.left = left
        self.right = right

def build_kdtree(points, depth=0):

    n = len(points)
    
    # Περίπτωση βάσης: Αν υπάρχει 1 σημείο, φτιάχνουμε φύλλο
    if n == 1:
        return Node(is_leaf=True, point=points[0])
    
    # Αν η λίστα είναι κενή
    if n == 0:
        return None
    
    # Εσωτερικός Κόμβος: Επιλογή άξονα και διαχωρισμός
    axis = depth % 2 # 0 για x, 1 για y
    
    # Ταξινόμηση σημείων βάσει του τρέχοντος άξονα
    points.sort(key=lambda p: p[axis])
    
    mid = n // 2
    
    # Ως τιμή διαχωρισμού (split_value) επιλέγουμε την τιμή του μέσου στοιχείου.
    split_val = points[mid][axis]
    
    return Node(
        is_leaf=False,
        split_value=split_val,
        axis=axis,
        left=build_kdtree(points[:mid], depth + 1),
        right=build_kdtree(points[mid:], depth + 1)
    )

def range_search(node, rect, found_points):
    """
    Ορθογώνια Αναζήτηση.
    rect: [x_min, x_max, y_min, y_max]
    found_points: Λίστα για αποθήκευση των σημείων που βρέθηκαν
    """
    if node is None:
        return

    x_min, x_max, y_min, y_max = rect

    # --- ΠΕΡΙΠΤΩΣΗ ΦΥΛΛΟΥ ---
    if node.is_leaf:
        px, py = node.point
        # Έλεγχος αν το σημείο είναι εντός του ορθογωνίου
        if x_min <= px <= x_max and y_min <= py <= y_max:
            found_points.append(node.point)
        return

    # --- ΠΕΡΙΠΤΩΣΗ ΕΣΩΤΕΡΙΚΟΥ ΚΟΜΒΟΥ ---
    if node.axis == 0: # Κάθετος διαχωρισμός (x)
        # Αν το min x της περιοχής είναι αριστερά της τομής -> Ψάξε αριστερά
        if x_min < node.split_value:
            range_search(node.left, rect, found_points)
        # Αν το max x της περιοχής είναι δεξιά της τομής -> Ψάξε δεξιά
        if x_max >= node.split_value:
            range_search(node.right, rect, found_points)
            
    else: # Οριζόντιος διαχωρισμός (y)
        # Αν το min y είναι κάτω από την τομή -> Ψάξε αριστερά/κάτω
        if y_min < node.split_value:
            range_search(node.left, rect, found_points)
        # Αν το max y είναι πάνω από την τομή -> Ψάξε δεξιά/πάνω
        if y_max >= node.split_value:
            range_search(node.right, rect, found_points)


def plot_partition(node, min_x, max_x, min_y, max_y, ax):
    
    if node is None: return

    if node.is_leaf:
        # Στα φύλλα σχεδιάζουμε τα σημεία
        px, py = node.point
        ax.plot(px, py, 'o', color='black', markersize=6)
        return

    # Στους εσωτερικούς κόμβους σχεδιάζουμε τη γραμμή
    sv = node.split_value
    
    if node.axis == 0: # Vertical Split (Red)
        ax.plot([sv, sv], [min_y, max_y], color='red', linewidth=1, alpha=0.6)
        plot_partition(node.left, min_x, sv, min_y, max_y, ax)
        plot_partition(node.right, sv, max_x, min_y, max_y, ax)
    else: # Horizontal Split (Blue)
        ax.plot([min_x, max_x], [sv, sv], color='blue', linewidth=1, alpha=0.6)
        plot_partition(node.left, min_x, max_x, min_y, sv, ax)
        plot_partition(node.right, min_x, max_x, sv, max_y, ax)

def plot_structure(node, x, y, dx, dy, ax):
    """Σχεδιάζει το δέντρο ως γράφημα (κόμβοι και ακμές)."""
    if node is None: return

    # Χρώμα: Άσπρο για εσωτερικούς, Πράσινο για φύλλα
    face_color = 'lightgreen' if node.is_leaf else 'white'
    
    # Σχεδίαση κύκλου
    ax.plot(x, y, 'o', color=face_color, markeredgecolor='black', markersize=25)
    
    # Ετικέτα κειμένου
    if node.is_leaf:
        label = f"{node.point[0]:.1f}\n{node.point[1]:.1f}"
        font_size = 7
    else:
        axis_char = 'x' if node.axis == 0 else 'y'
        label = f"{axis_char}\n{node.split_value:.2f}"
        font_size = 8
        
    ax.text(x, y, label, ha='center', va='center', fontsize=font_size)

    # Σχεδίαση γραμμών προς τα παιδιά
    if node.left:
        ax.plot([x, x - dx], [y, y - dy], 'k-', linewidth=1, zorder=-1)
        plot_structure(node.left, x - dx, y - dy, dx/2, dy, ax)
        
    if node.right:
        ax.plot([x, x + dx], [y, y - dy], 'k-', linewidth=1, zorder=-1)
        plot_structure(node.right, x + dx, y - dy, dx/2, dy, ax)


def main():

    print("--- Οπτικοποίηση Δέντρου και Υποδιαίρεσης ---")
    np.random.seed(42)
    # Δημιουργούμε 12 σημεία για να είναι ευανάγνωστο το γράφημα
    points_small = np.random.rand(12, 2).tolist()
    
    tree_small = build_kdtree(points_small)
    
    fig1, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 7))
    
    ax1.set_title("Υποδιαίρεση Επιπέδου με KD-Tree")
    ax1.set_xlim(0, 1); ax1.set_ylim(0, 1)
    ax1.set_aspect('equal')
    plot_partition(tree_small, 0, 1, 0, 1, ax1)
    
    ax2.set_title("Δομή KD-Tree)")
    plot_structure(tree_small, 0, 0, 8, 1.5, ax2)
    ax2.axis('off') 
    
    plt.tight_layout()
    plt.savefig('D2_visuals.png')
    print("  -> Το γράφημα αποθηκεύτηκε ως 'D2_visuals.png'")

    print("\n--- Ορθογώνια Αναζήτηση σε 200 σημεία ---")
    
    # 1. Δημιουργία 200 τυχαίων σημείων
    points_200 = np.random.rand(200, 2).tolist()
    
    # 2. Κατασκευή δέντρου
    tree_200 = build_kdtree(points_200)
    
    # 3. Ορισμός ορθογωνίου αναζήτησης [xmin, xmax, ymin, ymax]
    rect = [0.3, 0.7, 0.3, 0.6] 
    
    # 4. Αναζήτηση
    found = []
    range_search(tree_200, rect, found)
    print(f"  -> Βρέθηκαν {len(found)} σημεία εντός του ορθογωνίου {rect}.")
    
    # 5. Οπτικοποίηση
    pts_np = np.array(points_200)
    found_np = np.array(found)
    
    plt.figure(figsize=(10, 8))
    plt.title(f"Ορθογώνια Αναζήτηση (Found: {len(found)} points)")
    
    # Όλα τα σημεία (γκρι)
    plt.scatter(pts_np[:,0], pts_np[:,1], c='lightgray', label='Points P', s=30)
    
    # Σημεία που βρέθηκαν (κόκκινα)
    if len(found) > 0:
        plt.scatter(found_np[:,0], found_np[:,1], c='red', label='Inside Range', s=50, edgecolors='black')
        
    # Σχεδίαση του ορθογωνίου (μπλε)
    rx = [rect[0], rect[1], rect[1], rect[0], rect[0]]
    ry = [rect[2], rect[2], rect[3], rect[3], rect[2]]
    plt.plot(rx, ry, 'b--', linewidth=2, label='Query Rect')
    
    plt.xlim(0, 1); plt.ylim(0, 1)
    plt.legend()
    plt.savefig('D4_search_results.png')
    print("  -> Το αποτέλεσμα αναζήτησης αποθηκεύτηκε ως 'D4_search_results.png'")


if __name__ == "__main__":
    main()