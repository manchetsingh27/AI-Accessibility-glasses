🧠 AI Accessibility Glasses

An AI-powered assistive system designed to enhance the independence of visually impaired individuals through real-time computer vision and audio feedback.

🚀 Overview

AI Accessibility Glasses leverage computer vision, speech processing, and embedded systems to provide real-time environmental awareness. The system detects objects, reads text, recognizes faces, and responds to voice commands, all through an intuitive audio interface.

⚙️ Tech Stack
Programming Language: Python
Framework: Flask
Computer Vision: OpenCV, YOLO
OCR: EasyOCR / Tesseract
Face Recognition: dlib, face_recognition
Speech Processing: pyttsx3 / gTTS
Hardware Support: Raspberry Pi / Jetson Nano

🔑 Key Features
 Real-time Object Detection with audio alerts
 OCR Text Reading via voice command
 Face Recognition (known/unknown identification)
 Face Enrollment for adding new users
 Voice Command Interface for hands-free control
 Navigation Assistance for obstacle awareness
 Screenshot




🔹 Object Detection Output

<img width="689" height="401" alt="image" src="https://github.com/user-attachments/assets/e6e26b64-fd8d-45ef-84b5-d4ba7c64a3c5" />



🔹 OCR Text Reading
<img width="671" height="316" alt="image" src="https://github.com/user-attachments/assets/f97c8f6f-efff-46ab-84b7-66d690f71805" />


🔹 Face Recognition
<img width="680" height="491" alt="image" src="https://github.com/user-attachments/assets/9567f844-d267-432b-a85d-ab36cfb96fcd" />
<img width="689" height="559" alt="image" src="https://github.com/user-attachments/assets/5f556037-6201-42b1-a089-df2f030ff116" />

<img width="638" height="394" alt="image" src="https://github.com/user-attachments/assets/f36051a1-d476-4372-809b-cc12faad5ef0" />

🔹 Web Interface (Flask Dashboard)
<img width="728" height="398" alt="image" src="https://github.com/user-attachments/assets/72a53b74-4be4-4bb8-a88f-8ecedb9f0954" />

📂 Project Structure
project/
│── integrated_main.py
│── app.py
│── modules/
│   ├── object_detection.py
│   ├── ocr.py
│   ├── face_recognition.py
│   └── voice_module.py
│── database/
│── static/
│── templates/
│── screenshots/

▶️ How to Run
# Clone the repository
git clone https://github.com/your-username/ai-accessibility-glasses.git

# Navigate to project folder
cd ai-accessibility-glasses

# Install dependencies
pip install -r requirements.txt

# Run the main system
python integrated_main.py

💡 Highlights
Works offline for core features
Provides real-time audio feedback
Designed for low-latency performance
Optimized for edge devices

🔮 Future Enhancements
GPS-based navigation system
Mobile app integration
Cloud-based model updates
Multi-language voice support

🤝 Contribution

Contributions are welcome! Feel free to fork the repo and submit pull requests.
