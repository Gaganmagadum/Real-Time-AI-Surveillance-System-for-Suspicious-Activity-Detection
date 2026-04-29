import tkinter as tk
from PIL import Image, ImageTk
import cv2
from tkinter.filedialog import askopenfilename

root = tk.Tk()
root.state('zoomed')

img = Image.open("back5.jpg").resize((1530,900), Image.LANCZOS)
bg = ImageTk.PhotoImage(img)
tk.Label(root,image=bg).place(x=0,y=0)

def run_video(path):
    cap = cv2.VideoCapture(path)
    
    # Create background subtractor for motion detection
    fgbg = cv2.createBackgroundSubtractorMOG2(history=500, varThreshold=50, detectShadows=True)
    
    while True:
        ret, frame = cap.read()
        if not ret:
            break
            
        # Apply background subtraction
        fgmask = fgbg.apply(frame)
        
        # Remove noise with morphological operations
        _, fgmask = cv2.threshold(fgmask, 200, 255, cv2.THRESH_BINARY)
        kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5))
        fgmask = cv2.morphologyEx(fgmask, cv2.MORPH_OPEN, kernel)
        
        # Find contours
        contours, _ = cv2.findContours(fgmask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        
        suspicious = False
        for contour in contours:
            # If the contour is large enough, consider it suspicious activity
            if cv2.contourArea(contour) > 5000:
                x, y, w, h = cv2.boundingRect(contour)
                cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 0, 255), 3)
                suspicious = True
                
        if suspicious:
            cv2.putText(frame, "Suspicious Activity Detected!", (20, 50), 
                        cv2.FONT_HERSHEY_SIMPLEX, 1.2, (0, 0, 255), 3, cv2.LINE_AA)
        else:
            cv2.putText(frame, "Monitoring...", (20, 50), 
                        cv2.FONT_HERSHEY_SIMPLEX, 1.2, (0, 255, 0), 3, cv2.LINE_AA)

        cv2.imshow("Suspicious Activity Detection", frame)
        if cv2.waitKey(30) == 27: # ESC key
            break
            
    cap.release()
    cv2.destroyAllWindows()

def open_video():
    file = askopenfilename()
    if file.endswith(".mp4"):
        run_video(file)
    else:
        print("Select mp4 file")

tk.Button(root,text="Select Video",command=open_video).pack()

root.mainloop()