# photo reinforcement filter
import numpy as np
import cv2

# gaussian filter
def gaussian_filter(image, kernel_size=5, sigma=1.0):
    if kernel_size % 2 == 0:
        raise ValueError("Kernel size must be odd.")
    # Create Gaussian kernel
    ax = np.linspace(-(kernel_size // 2), kernel_size // 2, kernel_size)
    xx, yy = np.meshgrid(ax, ax)
    kernel = np.exp(-(xx**2 + yy**2) / (2 * sigma**2))
    kernel = kernel / np.sum(kernel)
    # Apply filter
    filtered_image = cv2.filter2D(image, -1, kernel)
    return filtered_image