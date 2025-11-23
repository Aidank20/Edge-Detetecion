import numpy as np
import cv2
import matplotlib.pyplot as plt
def display_image(title,image):
    plt.figure(figsize=(10,6))
    plt.imshow(image,cmap='gray')
    plt.title(title)
    plt.axis('off')
    plt.show()
def convert_to_grayscale(image_path):
    image=cv2.imread(image_path)
    gray_scale=cv2.cvtColor(image,cv2.COLOR_BGR2GRAY)
    return gray_scale
def edge_detection_canny(image_path):
    gray_image=convert_to_grayscale(image_path)
    print("Choose an edge detection method")
    print("1. Canny (default thresholds)")
    print("2. Canny (custom thresholds)")
    print("3. Gaussian Blur + Canny")
    while True:
        try:
            choice=int(input("Enter your choice (1-3)"))
            if choice==1:
                edge=cv2.Canny(gray_image,100,200)
                display_image("Canny Edge detection,'default'",edge)
            elif choice==2:
                lower=int(input("Enter lower thershold"))
                upper=int(input("Enter upper thershold"))
                edge = cv2.Canny(gray_image, lower, upper)
                display_image("Canny Edge Detection (custom thresholds)",edge)
            elif choice==3:
                kernel_size = int(input("Enter kernel size for Gaussian blur (must be odd, default:5):"))
                if kernel_size % 2 ==0:
                    print("Kernel size must be odd.Using default value of 5.")
                    kernel_size=5
                blurred_image = cv2.GaussianBlur(gray_image, (kernel_size, kernel_size),0)
                lower = int(input("Enter lower threshold for Canny: "))
                upper = int(input("Enter upper threshold for Canny: "))
                edges = cv2.Canny(blurred_image, lower, upper)
                display_image("Gaussian Blur - Canny Edge Detection", edges)
            else:
                print("Invalid choice. Please select a number between 1 and 3.")
        except ValueError:
            print("Invalid input.Pleas enter a number between 1 and 3")
edge_detection_canny("download (1).jfif")            