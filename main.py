import cv2
#load the image
image=cv2.imread("image.png")
#creat a resizable window
cv2.namedWindow("Intro to opencv",cv2.WINDOW_NORMAL)
#resize the window
cv2.resizeWindow("Intro to opencv",1000,500)
#show the image
cv2.imshow("Introduction to opencv",image)
#remain open until the user clicks on x
cv2.waitKey(0)
#close the window
cv2.destroyAllWindows()