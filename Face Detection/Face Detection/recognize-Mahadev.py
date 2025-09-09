import urllib.request
import cv2
import numpy as np
from keras.models import load_model
import time

# Load Haar Cascade and CNN model
classifier = cv2.CascadeClassifier(
    r'C:/Users/suraj/OneDrive/Desktop/CTTC TRAINING/Face Detection/Face Detection/haarcascade_frontalface_default.xml'
)
model = load_model(
    r"C:/Users/suraj/OneDrive/Desktop/CTTC TRAINING/Face Detection/Face Detection/Final_Model.h5"
)

# IP Camera URL
URL = 'http://192.0.0.4:8080/shot.jpg'

# Label mapping
def get_pred_label(pred):
    labels = ["himu", "suraj"]
    return labels[pred]

# Preprocessing for CNN
def preprocess(img):
    img = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    img = cv2.resize(img, (100, 100))
    img = cv2.equalizeHist(img)
    img = img.reshape(1, 100, 100, 1)
    img = img / 255.0
    return img

# Main loop
while True:
    try:
        # Fetch frame from IP camera
        img_url = urllib.request.urlopen(URL)
        image = np.array(bytearray(img_url.read()), dtype=np.uint8)
        frame = cv2.imdecode(image, cv2.IMREAD_COLOR)
        # Resize frame for better display
        frame = cv2.resize(frame, (800, 600))



        # Convert to grayscale for detection
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

        # Detect faces
        faces = classifier.detectMultiScale(gray, scaleFactor=1.3, minNeighbors=5, minSize=(30, 30))

        # Draw and predict
        for (x, y, w, h) in faces:
            face = frame[y:y+h, x:x+w]
            pred = model.predict(preprocess(face), verbose=0)
            label = get_pred_label(np.argmax(pred))

            cv2.rectangle(frame, (x, y), (x+w, y+h), (255, 0, 0), 2)
            cv2.putText(frame, label, (x, y - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (255, 0, 0), 2)

        # Display result
        cv2.imshow("Face Recognition", frame)
        

        # Exit on 'q'
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

        # Optional delay
        time.sleep(0.1)

    except Exception as e:
        print("Error:", e)
        time.sleep(1)

cv2.destroyAllWindows()