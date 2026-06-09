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
 Screenshots

(Add your screenshots in a screenshots/ folder and update paths below)

🔹 System Architecture




🔹 Object Detection Output




🔹 OCR Text Reading




🔹 Face Recognition




🔹 Web Interface (Flask Dashboard)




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
