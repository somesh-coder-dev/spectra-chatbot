# Spectra ChatGPT

A local AI chatbot application powered by Ollama and Streamlit, allowing you to interact with various local language models through an intuitive web interface.

## Features

- 🤖 **Multiple Model Support**: Choose from any Ollama models installed on your system
- 💬 **Chat Interface**: Clean and user-friendly chat interface built with Streamlit
- 🔄 **Streaming Responses**: Real-time word-by-word response generation
- 📝 **Conversation History**: Maintains chat history during your session
- 🚀 **Auto-Launch**: Automatically opens the chatbot in your browser

## Prerequisites

Before running Spectra ChatGPT, ensure you have:

1. **Python 3.7+** installed on your system
2. **Ollama** installed and running ([Download Ollama](https://ollama.ai))
3. At least one **Ollama model** downloaded (e.g., `ollama pull llama2`)

## Installation

### 1. Install Required Packages

Install the required Python packages using pip:

```bash
pip install ollama streamlit
```

Or use the requirements file:

```bash
pip install -r requriment.txt
```

**Required packages:**

- `ollama` (v0.3.1 or higher)
- `streamlit` (v1.37.1 or higher)

### 2. Download Ollama Models

Make sure you have at least one Ollama model downloaded:

```bash
ollama pull llama2
# Or other models like:
# ollama pull mistral
# ollama pull codellama
```

## How to Use

### Method 1: Using the Batch File (Windows)

Double-click `spectra_chatbot.bat` to launch the application automatically.

### Method 2: Using the Python Runner Script

Run the launcher script:

```bash
python run_chatbot.py
```

This will:

1. Start the Streamlit server
2. Automatically open your default browser to `http://localhost:8501`
3. Display the Spectra ChatGPT interface

### Method 3: Direct Streamlit Launch

Run Streamlit directly:

```bash
streamlit run spectra_chatgpt.py
```

Then manually navigate to `http://localhost:8501` in your browser.

## Using the Chatbot

1. **Select a Model**: Use the dropdown menu at the top to choose from your installed Ollama models
2. **Start Chatting**: Type your message in the chat input box at the bottom
3. **View Responses**: Watch as the AI responds in real-time with streaming text
4. **Continue Conversation**: Your chat history is maintained throughout the session

## How It Works

### Application Architecture

```
┌─────────────────────────────────────────┐
│         run_chatbot.py                  │
│  (Launcher & Process Manager)           │
└─────────────────┬───────────────────────┘
                  │
                  ▼
┌─────────────────────────────────────────┐
│      spectra_chatgpt.py                 │
│    (Streamlit Web Interface)            │
└─────────────────┬───────────────────────┘
                  │
                  ▼
┌─────────────────────────────────────────┐
│          Ollama API                     │
│     (Local LLM Processing)              │
└─────────────────────────────────────────┘
```

### Component Details

#### 1. run_chatbot.py (Launcher)

- Starts the Streamlit server as a subprocess
- Automatically opens your web browser to the application
- Manages the server process lifecycle
- Handles graceful shutdown on exit

#### 2. spectra_chatgpt.py (Main Application)

- **Model Selection**: Queries Ollama for available models and presents them in a dropdown
- **Session State Management**: Uses Streamlit's session state to maintain:
  - Chat message history
  - Selected model configuration
- **Streaming Response**:
  - Sends user messages to the selected Ollama model
  - Streams the response word-by-word for a natural chat experience
  - Appends messages to history for context-aware conversations

#### 3. Ollama Integration

- Connects to the local Ollama service
- Processes queries using your selected model
- Returns streaming responses for real-time display

## File Structure

```
Spectra chatbot/
├── spectra_chatgpt.py        # Main Streamlit application
├── run_chatbot.py             # Launcher script with auto-open browser
├── spectra_chatbot.bat        # Windows batch file for easy launching
├── requriment.txt             # Python package dependencies
├── informtion about spectra.txt   # Additional project notes
└── README.md                  # This file
```

## Configuration

### Updating Python Path in run_chatbot.py

If you're using a virtual environment, update the path in [run_chatbot.py](run_chatbot.py):

```python
venv_python = r"YOUR_VENV_PATH\Scripts\python.exe"
streamlit_script = r"YOUR_PROJECT_PATH\spectra_chatgpt.py"
```

## Troubleshooting

### Ollama Connection Issues

**Problem**: "Cannot connect to Ollama"

- **Solution**: Ensure Ollama is running. Start it with `ollama serve` or check if the Ollama service is active.

### No Models Available

**Problem**: The model dropdown is empty

- **Solution**: Download at least one model: `ollama pull llama2`

### Port Already in Use

**Problem**: "Address already in use: 8501"

- **Solution**: Kill any existing Streamlit processes or specify a different port:
  ```bash
  streamlit run spectra_chatgpt.py --server.port 8502
  ```

### Browser Doesn't Open Automatically

**Problem**: Server starts but browser doesn't open

- **Solution**: Manually navigate to `http://localhost:8501` in your browser

### Virtual Environment Issues

**Problem**: "Module not found" errors

- **Solution**: Ensure packages are installed in your active Python environment:
  ```bash
  pip install ollama streamlit
  ```

## Stopping the Application

- **If using run_chatbot.py**: Press `Ctrl+C` in the terminal (the script automatically terminates the server)
- **If using direct Streamlit**: Press `Ctrl+C` in the terminal
- **Close the browser tab**: This doesn't stop the server; you must terminate the terminal process

## Advanced Usage

### Custom Model Parameters

You can modify [spectra_chatgpt.py](spectra_chatgpt.py) to add custom parameters to the Ollama chat call:

```python
stream = ollama.chat(
    model=st.session_state["model"],
    messages=st.session_state["messages"],
    stream=True,
    options={
        "temperature": 0.7,
        "top_p": 0.9,
        # Add more parameters as needed
    }
)
```

### Persistent Chat History

To save chat history between sessions, add file I/O to save/load `st.session_state["messages"]`.

## Credits

Built with:

- [Ollama](https://ollama.ai) - Run large language models locally
- [Streamlit](https://streamlit.io) - Fast web app framework for Python

## License

This project is open-source and available for personal and educational use.

---

**Enjoy chatting with Spectra ChatGPT! 🚀**
