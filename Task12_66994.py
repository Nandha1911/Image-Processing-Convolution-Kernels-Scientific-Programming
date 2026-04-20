"""
Image Processing Script — Python conversion of Task12_66994.m
Filters: Gaussian Blur, Edge Detection, Sharpen
Requires: numpy, matplotlib, Pillow (pip install numpy matplotlib Pillow)
"""

import numpy as np
import matplotlib.pyplot as plt
from PIL import Image
import os

# ── Manual ───────────────────────────────────────────────────
print("""
Manual to run this program:

1. Enter the image filename with format .pgm (example: 512.pgm)

2. Enter the number of times to apply each filter (Gauss blur,
   Edge detection, Sharpen) as positive integers.
   If a filter is not needed, enter 0.

3. After the processed image is displayed, you will be asked
   whether to save the file. If yes, type the filename with
   format .pgm (example: 512_Gauss.pgm)
""")

# ── Read image ───────────────────────────────────────────────
bb = input("Please select the image file that want to be processed:\n").strip()

if not os.path.exists(bb):
    print(f"Error: File '{bb}' not found. Make sure it is in the same folder as this script.")
    exit()

IM = np.array(Image.open(bb))          # uint8 array
AM = IM.astype(np.float64)             # float64 for computation

# ── User inputs ──────────────────────────────────────────────
def get_positive_int(prompt):
    while True:
        try:
            val = int(input(prompt))
            if val >= 0:
                return val
            print("Please enter 0 or a positive integer.")
        except ValueError:
            print("Invalid input. Please enter an integer.")

g = get_positive_int("Enter the number of times to run gauss filter:\n")
e = get_positive_int("Enter the number of times to run edge detection filter:\n")
s = get_positive_int("Enter the number of times to run sharpen filter:\n")

# ── Filter kernels ───────────────────────────────────────────
Ed = np.array([[0, -1,  0],
               [-1,  4, -1],
               [0, -1,  0]], dtype=np.float64)   # Edge detection

Gd = np.array([[1/16, 2/16, 1/16],
               [2/16, 4/16, 2/16],
               [1/16, 2/16, 1/16]], dtype=np.float64)  # Gauss blur

Sh = np.array([[0, -1,  0],
               [-1,  5, -1],
               [0, -1,  0]], dtype=np.float64)   # Sharpen

# ── Pad image (replicate border — same as MATLAB padarray) ───
result = np.pad(AM, pad_width=1, mode='edge')
m, n = result.shape

# ── Convolution function (matches MATLAB nested loop logic) ──
def apply_filter(padded, kernel):
    """Apply a 3x3 filter via element-wise multiply + sum (matches MATLAB logic)."""
    m, n = padded.shape
    output = padded.copy()
    for a in range(m - 2):
        for b in range(n - 2):
            acc = padded[a:a+2+1, b:b+2+1]   # 3x3 patch
            output[a+1, b+1] = np.sum(acc * kernel)
    return output

# ── Gauss blur ───────────────────────────────────────────────
print(f"\nApplying Gauss blur {g} time(s)..." if g > 0 else "\nSkipping Gauss blur.")
for i in range(g):
    print(f"  Gauss pass {i+1}/{g}...")
    result = apply_filter(result, Gd)

# ── Edge detection ───────────────────────────────────────────
print(f"Applying Edge detection {e} time(s)..." if e > 0 else "Skipping Edge detection.")
for j in range(e):
    print(f"  Edge detection pass {j+1}/{e}...")
    result = apply_filter(result, Ed)

# ── Sharpen ──────────────────────────────────────────────────
print(f"Applying Sharpen {s} time(s)..." if s > 0 else "Skipping Sharpen.")
for k in range(s):
    print(f"  Sharpen pass {k+1}/{s}...")
    result = apply_filter(result, Sh)

# ── Clip, convert back to uint8, remove padding ─────────────
result_clipped = np.clip(result, 0, 255)
recall = result_clipped[1:m-1, 1:n-1].astype(np.uint8)

# ── Display ──────────────────────────────────────────────────
fig, axes = plt.subplots(1, 2, figsize=(10, 5))
fig.suptitle("Image Processing Result", fontsize=13)

axes[0].imshow(AM.astype(np.uint8), cmap='gray', vmin=0, vmax=255)
axes[0].set_title("Original")
axes[0].axis('off')

axes[1].imshow(recall, cmap='gray', vmin=0, vmax=255)
axes[1].set_title("Filtered Image")
axes[1].axis('off')

plt.tight_layout()
plt.show(block=False)
plt.pause(0.5)

# ── Save prompt ──────────────────────────────────────────────
ss = input("\nAre you want to save the file: yes or no\n").strip().lower()
if ss == "yes":
    gg = input("Please type the name of the file (example: output.pgm):\n").strip()
    Image.fromarray(recall).save(gg)
    print(f"\nThe file has been saved under the name: {gg}")
else:
    print("\nThe displayed image has not been saved. Thank you.")

plt.close()
