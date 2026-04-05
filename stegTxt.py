import cv2
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
def strToBytes(string) -> list:
    res = list()
    i=0
    for c in string:
        res.append([])
        temp = ord(c)
        while temp>0:
            res[i].append(temp%2)
            temp = temp//2
        res[i].reverse()
        while len(res[i]) < 8:
            res[i].insert(0, 0)
        i+=1
    flat = [bit for sublist in res for bit in sublist]
    return flat

def bytesToStr(listOfBytes) -> str:
    res = list()
    temp=0
    for i in range(len(listOfBytes)):
        if(i%8==0 and i>0): 
            res.append(chr(temp))
            temp=0
        temp = temp*2 + listOfBytes[i]
    res.append(chr(temp))
    return "".join(res)

def stegano(img, stri):
    asciiArray = strToBytes(stri)
    key = 0
    for i in range(img.shape[0]):
        for j in range(img.shape[1]):
            if key >= len(asciiArray): 
                return img
            img[i, j] = (img[i, j] & ~1) | asciiArray[key]
            key += 1
    return img

def destagano(img, file_path):
    listOfBytes = list()
    for i in range(img.shape[0]):
        for j in range(img.shape[1]):
            listOfBytes.append(img[i,j]&1)
    decoded = bytesToStr(listOfBytes)
    with open(file_path, 'w', encoding='utf-8') as file:
        file.write(decoded)

img = cv2.imread('test.png', cv2.IMREAD_GRAYSCALE)
destagano(img, "res.txt")