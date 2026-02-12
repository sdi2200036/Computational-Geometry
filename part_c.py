import numpy as np
import matplotlib.pyplot as plt
from scipy.spatial import ConvexHull
from mpl_toolkits.mplot3d import Axes3D


def delaunay_lifting_algorithm(points_2d):

    n = len(points_2d)
    
    #Ανύψωση σημείων στο παραβολοειδές z = x^2 + y^2
    z = points_2d[:, 0]**2 + points_2d[:, 1]**2
    points_3d = np.column_stack((points_2d, z))
    
    #Υπολογισμός 3D Κυρτού Περιβλήματος
    hull = ConvexHull(points_3d)
    
    #Εύρεση του Κάτω Περιβλήματος (Lower Hull)
    delaunay_triangles = []
    
    # Το ConvexHull της scipy επιστρέφει 'equations' για κάθε έδρα: [a, b, c, d]
    # όπου ax + by + cz + d = 0 είναι η εξίσωση του επιπέδου.
    # Το διάνυσμα (a, b, c) είναι το κάθετο διάνυσμα που δείχνει προς τα έξω.
    # Για το "κάτω" μέρος του περιβλήματος, θέλουμε το c να είναι αρνητικό 
    # (να κοιτάει προς τα κάτω).
    
    for simplex, equation in zip(hull.simplices, hull.equations):
        normal_z = equation[2] 
        
        # Αν η συνιστώσα z του κάθετου διανύσματος είναι αρνητική, 
        # τότε η έδρα ανήκει στο Lower Hull.
        if normal_z < 0:
            delaunay_triangles.append(simplex)
            
    return np.array(delaunay_triangles), points_3d


def visualize_delaunay_steps():
    print("--- Οπτικοποίηση Βημάτων Delaunay ---")
    
    np.random.seed(15)
    points_2d = np.random.rand(10, 2)

    triangles, points_3d = delaunay_lifting_algorithm(points_2d)
    

    fig = plt.figure(figsize=(12, 10))
    fig.suptitle("Βήματα Κατασκευής Delaunay (Μέθοδος Ανύψωσης)", fontsize=16)

    #Αρχικά Σημεία 2D
    ax1 = fig.add_subplot(2, 2, 1)
    ax1.scatter(points_2d[:, 0], points_2d[:, 1], c='blue', s=50)
    ax1.set_title("Βήμα 1: Αρχικά Σημεία (2D)")
    ax1.set_xlim(-0.1, 1.1); ax1.set_ylim(-0.1, 1.1)
    ax1.set_aspect('equal')

    #Ανύψωση στο Παραβολοειδές
    ax2 = fig.add_subplot(2, 2, 2, projection='3d')
    # Σχεδίαση του πλέγματος του παραβολοειδούς για αναφορά
    x_grid = np.linspace(0, 1, 20)
    y_grid = np.linspace(0, 1, 20)
    X, Y = np.meshgrid(x_grid, y_grid)
    Z = X**2 + Y**2
    ax2.plot_wireframe(X, Y, Z, color='gray', alpha=0.1)
    
    # Τα σημεία πάνω στην επιφάνεια
    ax2.scatter(points_3d[:, 0], points_3d[:, 1], points_3d[:, 2], c='red', s=40, depthshade=False)
    ax2.set_title("Βήμα 2: Ανύψωση σε z = x² + y²")
    ax2.view_init(elev=20, azim=-45)

    #3D Lower Convex Hull
    ax3 = fig.add_subplot(2, 2, 3, projection='3d')
    ax3.scatter(points_3d[:, 0], points_3d[:, 1], points_3d[:, 2], c='red', s=20)
    
    # Σχεδίαση των τριγώνων του Lower Hull
    for simplex in triangles:
        # simplex περιέχει τους δείκτες των 3 σημείων
        pts = points_3d[simplex]
        # Κλείσιμο τριγώνου για σχεδίαση
        tri = np.vstack([pts, pts[0]]) 
        ax3.plot(tri[:, 0], tri[:, 1], tri[:, 2], 'k-', linewidth=1)
        # Γέμισμα τριγώνου (διαφάνεια)
        ax3.plot_trisurf(pts[:,0], pts[:,1], pts[:,2], color='cyan', alpha=0.3)
        
    ax3.set_title("Βήμα 3: Κάτω Κυρτό Περίβλημα (Lower Hull)")
    ax3.view_init(elev=20, azim=-45)

    #Προβολή στο 2D (Τελική Τριγωνοποίηση)
    ax4 = fig.add_subplot(2, 2, 4)
    ax4.scatter(points_2d[:, 0], points_2d[:, 1], c='blue', s=50, zorder=3)
    
    # Σχεδίαση των ακμών στο 2D
    for simplex in triangles:
        pts = points_2d[simplex]
        tri = np.vstack([pts, pts[0]])
        ax4.plot(tri[:, 0], tri[:, 1], 'g-', linewidth=1)
        
    ax4.set_title("Βήμα 4: Προβολή στο επίπεδο (Delaunay)")
    ax4.set_xlim(-0.1, 1.1); ax4.set_ylim(-0.1, 1.1)
    ax4.set_aspect('equal')

    plt.tight_layout()
    plt.savefig('delaunay_steps.png')
    print("Το γράφημα των βημάτων αποθηκεύτηκε ως 'delaunay_steps.png'")


def run_full_delaunay():
    print("\n--- Τριγωνοποίηση Delaunay ---")
    
    np.random.seed(42)
    points = np.random.rand(50, 2)
    
    simplices, _ = delaunay_lifting_algorithm(points)
    
    plt.figure(figsize=(8, 8))
    plt.title(f"Τελική Τριγωνοποίηση Delaunay (50 σημεία)\nΥλοποίηση: Μέθοδος Ανύψωσης")
    
    # Σχεδίαση σημείων
    plt.plot(points[:, 0], points[:, 1], 'o', color='black', markersize=4)
    
    # Σχεδίαση τριγώνων
    plt.triplot(points[:, 0], points[:, 1], simplices, color='blue', linewidth=0.8)
    
    plt.xlim(-0.05, 1.05); plt.ylim(-0.05, 1.05)
    plt.gca().set_aspect('equal')
    
    plt.savefig('delaunay_final.png')
    print("Η τελική τριγωνοποίηση αποθηκεύτηκε ως 'delaunay_final.png'")

if __name__ == "__main__":
    visualize_delaunay_steps()
    run_full_delaunay()