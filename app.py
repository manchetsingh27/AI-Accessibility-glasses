from flask import Flask, render_template
from flask_socketio import SocketIO
import threading
import integrated_main  # your AI project

app = Flask(__name__)
socketio = SocketIO(app, cors_allowed_origins="*")

ai_thread = None
ai_running = False

@app.route("/")
def index():
    return render_template("index.html")  # your HTML file

# Start AI assistant
@socketio.on("start_assistant")
def start_assistant():
    global ai_thread, ai_running
    if not ai_running:
        ai_running = True
        print("Starting AI assistant...")
        ai_thread = threading.Thread(target=integrated_main.start_ai_loop, args=(lambda: ai_running,))
        ai_thread.start()

# Stop AI assistant
@socketio.on("stop_assistant")
def stop_assistant():
    global ai_running
    ai_running = False
    print("Stopping AI assistant...")
    integrated_main.stop_ai()

if __name__ == "__main__":
    socketio.run(app, debug=True)
