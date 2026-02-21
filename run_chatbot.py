import os
import subprocess
import webbrowser
import time
import signal

# Path to your virtual environment's Python executable
venv_python = r"E:\Developers Files\globalenv\Scripts\python.exe"

# Path to your Streamlit script
streamlit_script = r"E:\DOING ALL HERE\Spectra chatbot\spectra_chatgpt.py"

# Start the Streamlit server
process = subprocess.Popen(
    [venv_python, "-m", "streamlit", "run", streamlit_script])

# Give Streamlit time to start
time.sleep(5)

# Open the default web browser to the Streamlit app
webbrowser.open("http://localhost:8501")

try:
    # Monitor the Streamlit server
    while process.poll() is None:
        time.sleep(1)
except KeyboardInterrupt:
    pass
finally:
    # Automatically terminate the Streamlit server when done
    os.kill(process.pid, signal.SIGTERM)
