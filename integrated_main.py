# your_ai_project.py (modified)
import cv2
import numpy as np
import pytesseract
import pyttsx3
import threading
import time
import speech_recognition as sr
import face_recognition
import pickle
import os
import re

_stop_flag = False  # global flag to stop AI

import base64
def emit_frame_to_browser(frame, socket):
    _, buffer = cv2.imencode('.jpg', frame)
    frame_b64 = base64.b64encode(buffer).decode('utf-8')
    socket.emit("video_stream", "data:image/jpeg;base64," + frame_b64)


def start_ai_loop(running_check):
    """
    Main AI loop.
    running_check() -> returns True/False (Flask tells us whether to continue)
    """
    cap = cv2.VideoCapture(0)
    
    while running_check() and cap.isOpened():
        ret, frame = cap.read()
        if not ret:
            break

        

        # ---------------------------------------------
        # 🧠 CONFIGURATIONS
        # ---------------------------------------------
        pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"
        OBJECT_CONF_THRESH = 0.5
        announce_interval = 4  # seconds
        face_cooldown_seconds = 10
        
        # ---------------------------------------------
        # 🗣️ TEXT-TO-SPEECH FUNCTION (shared)
        # ---------------------------------------------
        def speak(text):
            """Speak text in a separate thread (non-blocking)."""
            def run_tts(msg):
                try:
                    engine = pyttsx3.init()
                    engine.setProperty('rate', 160)
                    engine.setProperty('volume', 1.0)
                    engine.say(msg)
                    engine.runAndWait()
                    engine.stop()
                except Exception as e:
                    print("⚠️ Speech error:", e)
            threading.Thread(target=run_tts, args=(text,), daemon=True).start()
        
        # ---------------------------------------------
        # 🧩 OCR FUNCTION
        # ---------------------------------------------
        def read_text_from_frame(frame):
            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            gray = cv2.medianBlur(gray, 3)
            extracted_text = pytesseract.image_to_string(gray)
            return extracted_text.strip()
        
        # ---------------------------------------------
        # 🎙️ VOICE COMMAND LISTENER FOR OCR
        # ---------------------------------------------
        ocr_quit_flag = False
        read_flag = False
        
        def listen_for_ocr_commands():
            """Continuously listens for 'read text' or 'quit'."""
            global ocr_quit_flag, read_flag
            recognizer = sr.Recognizer()
            mic = sr.Microphone()
            with mic as source:
                recognizer.adjust_for_ambient_noise(source)
            while not ocr_quit_flag:
                try:
                    with mic as source:
                        audio = recognizer.listen(source, timeout=5, phrase_time_limit=4)
                    command = recognizer.recognize_google(audio).lower()
        
                    if "quit" in command:
                        print("🛑 Voice command 'quit' detected. Exiting...")
                        ocr_quit_flag = True
                        break
                    elif "read text" in command:
                        print("🎙️ Voice command 'read text' detected.")
                        read_flag = True
        
                except (sr.WaitTimeoutError, sr.UnknownValueError, sr.RequestError):
                    continue
        
        # ---------------------------------------------
        # ⚙️ LOAD YOLO MODEL
        # ---------------------------------------------
        print("⚙️ Loading YOLOv3 model...")
        net = cv2.dnn.readNet("yolov3.weights", "yolov3.cfg")
        with open("coco.names", "r") as f:
            classes = [line.strip() for line in f.readlines()]
        layer_names = net.getLayerNames()
        output_layers = [layer_names[i - 1] for i in net.getUnconnectedOutLayers()]
        
        # ---------------------------------------------
        # FACE RECOGNITION FUNCTIONS (unchanged)
        # ---------------------------------------------
        def listen_command():
            r = sr.Recognizer()
            with sr.Microphone() as source:
                print("🎤 Listening for voice command...")
                audio = r.listen(source, phrase_time_limit=5)
            try:
                command = r.recognize_google(audio).lower()
                print(f"Voice Command: {command}")
                return command
            except sr.UnknownValueError:
                return ""
            except sr.RequestError:
                speak("Speech recognition service unavailable.")
                return ""
        
        def load_database(db_path="face_database.pkl"):
            if os.path.exists(db_path):
                with open(db_path, "rb") as f:
                    return pickle.load(f)
            else:
                return {}
        
        def save_database(face_db, db_path="face_database.pkl"):
            with open(db_path, "wb") as f:
                pickle.dump(face_db, f)
        
        def generate_face_id(face_db):
            return str(len(face_db) + 1)
        
        def add_face_from_frame(frame, Person_Name):
            face_db = load_database()
            rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            rgb_frame = np.ascontiguousarray(rgb_frame, dtype=np.uint8)
        
            face_locations = face_recognition.face_locations(rgb_frame)
            if not face_locations:
                speak("No clear face detected. Try again.")
                print("No clear face detected.")
                return
        
            encodings = face_recognition.face_encodings(rgb_frame, face_locations)
            if not encodings:
                speak("No face encodings found. Try again.")
                print("No face encodings found.")
                return
        
            Face_Id = generate_face_id(face_db)
            face_db[Face_Id] = {
                "Person_Name": Person_Name,
                "Face_Encoding": encodings[0]
            }
            save_database(face_db)
            speak(f"Face of {Person_Name} saved successfully with ID {Face_Id}.")
            print(f"✅ Face of {Person_Name} saved successfully.")
        
        def check_for_enrollment_command(frame):
            command = listen_command()
            match = re.search(r"save this person as (.+)", command)
            if match:
                name = match.group(1).strip().capitalize()
                speak(f"Starting enrollment for {name}.")
                add_face_from_frame(frame, name)
        
        # ---------------------------------------------
        # 🎥 MAIN COMBINED LOOP
        # ---------------------------------------------
        def main():
            global read_flag, ocr_quit_flag
            print("🎥 Starting AI Accessibility Glasses System (Combined)...")
            speak("   System Activated")
        
            print("👉 Object detection and face recognition running continuously.")
            print("👉 Say 'read text' or press 'k' for OCR.")
            print("👉 Say 'Save this person as <name>' or press 'E' for face enrollment.")
            print("👉 Say 'quit' or press 'Q' to exit.\n")
        
            cap = cv2.VideoCapture(0)
            threading.Thread(target=listen_for_ocr_commands, daemon=True).start()
        
            last_announcement = 0
            last_text = ""
            ocr_cooldown = 5
            last_text_time = 0
            face_last_spoken = {}
            face_cooldown_seconds = 10
            face_db = load_database()
            last_listen_time = 0
            listen_interval = 13  # face enrollment voice interval
        
            while True:
                ret, frame = cap.read()
                if not ret:
                    break
        
                current_time = time.time()
        
                # ---------------- Object Detection ----------------
                height, width, _ = frame.shape
                blob = cv2.dnn.blobFromImage(frame, 1/255.0, (416, 416), swapRB=True, crop=False)
                net.setInput(blob)
                outs = net.forward(output_layers)
        
                detected_objects = set()
                for out in outs:
                    for detection in out:
                        scores = detection[5:]
                        class_id = np.argmax(scores)
                        confidence = scores[class_id]
                        if confidence > OBJECT_CONF_THRESH:
                            label = classes[class_id]
                            detected_objects.add(label)
        
                if detected_objects and (current_time - last_announcement > announce_interval):
                    text = "I can see " + ", ".join(list(detected_objects))
                    print("🔊", text)
                    speak(text)
                    last_announcement = current_time
        
                # ---------------- Face Recognition ----------------
                if face_db:
                    known_encodings = [data["Face_Encoding"] for data in face_db.values()]
                    known_names = [data["Person_Name"] for data in face_db.values()]
                else:
                    known_encodings, known_names = [], []
        
                rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
                face_locations = face_recognition.face_locations(rgb_frame)
                face_encodings = face_recognition.face_encodings(rgb_frame, face_locations)
        
                for (top, right, bottom, left), face_encoding in zip(face_locations, face_encodings):
                    matches = face_recognition.compare_faces(known_encodings, face_encoding, tolerance=0.5)
                    name = "Unknown"
        
                    if True in matches:
                        first_match_index = matches.index(True)
                        name = known_names[first_match_index]
        
                    if name not in face_last_spoken or current_time - face_last_spoken[name] > face_cooldown_seconds:
                        if name != "Unknown":
                            print(f"✅ Recognized: {name}")
                            speak(f"{name} detected.")
                        else:
                            print("⚠️ Unknown face detected.")
                            speak("Unknown person detected.")
                        face_last_spoken[name] = current_time
        
                    cv2.rectangle(frame, (left, top), (right, bottom), (0, 255, 0), 2)
                    cv2.putText(frame, name, (left, top - 10),
                                cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 255), 2)
        
                cv2.putText(frame, "Press 'Q' to quit | 'E' to enroll | 'K' OCR", (20, 40),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
                cv2.imshow("AI Accessibility Glasses", frame)
        
                # ---------------- OCR TRIGGER ----------------
                key = cv2.waitKey(1) & 0xFF
                if key in [ord('q'), ord('Q')] or ocr_quit_flag:
                    break
                if key in [ord('k'), ord('K')]:
                    print("⌨️ Keyboard command 'k' detected.")
                    read_flag = True

                if read_flag and (current_time - last_text_time > ocr_cooldown):
                    text = read_text_from_frame(frame)
                    if text and text != last_text:
                        print(f"📝 Detected Text:\n{text}\n")
                        speak(f"The detected text says: {text}")
                        last_text = text
                        last_text_time = current_time
                    elif not text:
                        print("❌ No readable text detected.")
                    read_flag = False
        
                # ---------------- Face Enrollment ----------------
                if current_time - last_listen_time > listen_interval:
                    last_listen_time = current_time
                    threading.Thread(target=check_for_enrollment_command, args=(frame.copy(),), daemon=True).start()
        
                if key in [ord('e'), ord('E')]:
                    speak("Enter the name of the person to enroll.")
                    name = input("Enter the person's name to enroll: ").strip().capitalize()
                    if name:
                        add_face_from_frame(frame, name)
                        face_db = load_database()  # reload after enrollment
        
            cap.release()
            cv2.destroyAllWindows()
            print("✅ Camera released. Process finished.")
        
        # ---------------------------------------------
        # 🚀 ENTRY POINT
        # ---------------------------------------------
        if __name__ == "__main__":
            main()


        time.sleep(0.1)  # optional small delay
        emit_frame_to_browser(frame, socket)
    cap.release()
    print("AI loop stopped.")

def stop_ai():
    """
    This can be used if you want an explicit stop flag.
    """
    global _stop_flag
    _stop_flag = True
