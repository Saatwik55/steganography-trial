import cv2
import numpy as np
import matplotlib.pyplot as plt

def toBytes(img) -> list:
    res = list()
    k=0
    for i in range(img.shape[0]):
        for j in range(img.shape[1]):
            res.append([])
            temp = img[i,j]
            while temp>0:
                res[k].append(temp%2)
                temp = temp//2
            res[k].reverse()
            while len(res[k]) < 8:
                res[k].insert(0, 0)
            k+=1
    flat = [bit for sublist in res for bit in sublist]
    return flat

def bytesToImg(listOfBytes):
    pixels = []
    for i in range(0, len(listOfBytes), 8):
        byte = listOfBytes[i:i + 8]
        pixel_value = int("".join(map(str, byte)), 2)
        pixels.append(pixel_value)
    res = np.array(pixels[:250000], dtype=np.uint8).reshape(500,500)
    return res

def stegano(img, secretImg):
    bytess = toBytes(secretImg)
    key = 0
    for i in range(img.shape[0]):
        for j in range(img.shape[1]):
            if key >= len(bytess): 
                return img
            img[i, j] = (img[i, j] & ~1) | bytess[key]
            key += 1
    return img

def destagano(img):
    listOfBytes = list()
    for i in range(img.shape[0]):
        for j in range(img.shape[1]):
            listOfBytes.append(img[i,j]&1)
    decoded = bytesToImg(listOfBytes)
    plt.imshow(decoded, cmap='gray')
    plt.show()

img = cv2.imread('image.png', cv2.IMREAD_GRAYSCALE)
src = cv2.imread('ironman.jpg', cv2.IMREAD_GRAYSCALE)
steganified = stegano(src, img)
cv2.imwrite('Steganified_image.png', steganified)
destagano(steganified)
