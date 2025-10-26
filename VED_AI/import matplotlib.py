import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle
import numpy as np

# --- Front View (Based on your Sketch) ---
def draw_front_view(ax):
    # Roller
    ax.add_patch(Circle((0, 0), 1.5, color='lightgray'))
    ax.text(0, -2, 'Roller', ha='center', va='top')

    # Shield Support (Simplified)
    ax.plot([-2.5, 2.5], [4, 4], color='gray', linewidth=3)  # Top bar
    ax.plot([-2.5, -2.5], [4, 2], color='gray', linewidth=3)  # Side supports
    ax.plot([2.5, 2.5], [4, 2], color='gray', linewidth=3)

    # Shield
    ax.add_patch(Rectangle((-3, 4), 6, 0.5, color='red'))
    ax.text(0, 4.25, 'Shield', ha='center', va='bottom')

    # Spring (Simplified)
    ax.plot([-3.5, -3.5], [3.5, 4], color='orange', linewidth=2)
    ax.text(-3.5, 3.25, 'Spring', ha='right', va='top')
     # Spring (Simplified)
    ax.plot([3.5, 3.5], [3.5, 4], color='orange', linewidth=2)
    ax.text(3.5, 3.25, 'Spring', ha='left', va='top')

    # Nozzle Support
    ax.plot([-0.8, 0.8], [2, 2], color='gray', linewidth=2)

    # Nozzle
    ax.add_patch(Rectangle((-0.5, 2), 1, 0.5, color='blue'))
    ax.text(0, 2.25, 'Nozzle', ha='center', va='bottom')

    # Handle Connection
    ax.plot([0, 0], [-1, -5], color='black', linewidth=2)
    ax.text(0, -5.5, 'Handle', ha='center', va='top')

   #Pipeline (Simplified)
    ax.plot([1,1], [-1, -5], color='black', linewidth=2)
    ax.text(1, -5.5, 'Pipeline', ha='center', va='top')

    #Thread
    ax.plot([3, 2], [2.5, -5], color='black', linewidth=2)
    ax.text(3, -5.5, 'Thread', ha='center', va='top')

    #Bulb syringe
    ax.add_patch(Circle((2, -6), 0.75, color='lightcoral'))
    ax.text(2, -6.75, 'Bulb Syringe', ha='center', va='top')

    ax.set_xlim(-7, 7)
    ax.set_ylim(-7, 7)
    ax.set_aspect('equal')
    ax.set_title('Front View (Based on Sketch)')

# --- Side View ---
def draw_side_view(ax):
    # Roller
    ax.add_patch(Rectangle((0, 2), 6, 1, color='lightgray'))
    ax.text(3, 2.5, 'Roller', ha='center', va='bottom')

    # Handle
    ax.plot([0, 0], [-1, -3], color='black', linewidth=2)
    ax.text(0.5, -3, 'Handle', ha='left', va='top')

    # Shield
    ax.add_patch(Rectangle((-1, 4), 3, 0.5, color='red'))
    ax.text(0.5, 4.25, 'Shield', ha='center', va='bottom')

    # Nozzle
    ax.add_patch(Rectangle((-0.5, 3), 1, 0.5, color='blue'))
    ax.text(0, 3.25, 'Nozzle', ha='center', va='bottom')

    # Spring (Simplified)
    ax.plot([-1.5, -1.5], [3.5, 4], color='orange', linewidth=2)
    ax.text(-1.5, 3.75, 'Spring', ha='right', va='center')

    # Thread
    ax.plot([-0.5, -2], [3.25, 1], color='brown', linestyle='--')
    ax.text(-1.25, 2, 'Thread', ha='center', va='bottom')

    # Bulb Syringe
    ax.add_patch(Circle((-2, -2), 0.75, color='lightcoral'))
    ax.text(-2, -2.75, 'Bulb Syringe', ha='center', va='top')

    # Paint Pipeline
    ax.plot([-0.5, -2], [3, -2], color='green', linestyle='--')
    ax.text(-1.25, 0.5, 'Paint Pipe', ha='center', va='bottom')

    ax.set_xlim(-4, 7)
    ax.set_ylim(-4, 5)
    ax.set_aspect('equal')
    ax.set_title('Side View')

# --- Create Figure and Axes ---
fig, axs = plt.subplots(1, 2, figsize=(14, 7))

# --- Draw Views ---
draw_front_view(axs[0])
draw_side_view(axs[1])

# --- Show Plot ---
plt.tight_layout()
plt.show()
