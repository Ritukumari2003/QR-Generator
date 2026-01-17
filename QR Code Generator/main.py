'''We are going to use a Python library to generate QR Codes and convert it to url'''
import qrcode

url = input("Enter the URL: ")
filename = input("Enter the name of the file to save it as: ")

if not(filename.endswith(".png")):
    filename = filename+".png"

img = qrcode.make(url)
img.save(filename)

