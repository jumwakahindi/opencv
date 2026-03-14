import cv2
image=cv2.imread("image.png")
#convert the imagecolor to grayscale
gray_image=cv2.cvtColor(image,cv2.COLOR_BGR2GRAY)
#display image
cv2.imshow('Grayscale image',gray_image)
key=cv2.waitKey(0)
#clixk on p ti save the gray image
if key==ord('p'):
    #save the image
    cv2.imwrite('processed.png',gray_image)
    print("Image saved")
else:
    print("Image not saved")
cv2.destroyAllWindows()