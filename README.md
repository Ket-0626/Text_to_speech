# Text to Speech Converter

A full-stack application that converts text to speech using Coqui TTS models. Features voice recording using Web Speech API, multiple voice models, and audio playback/download capabilities.

## Features

- **Voice Recording**: Convert speech to text in real-time using Web Speech API
- **Text to Speech**: Convert text to natural-sounding speech using Coqui TTS models
- **Multiple Voice Models**: Choose from different voice models (male/female/multi-speaker)
- **Audio Playback**: Listen to generated audio directly in the browser
- **Download Audio**: Save generated speech as WAV files
- **Responsive UI**: Clean, modern interface that works on all devices

## Project Structure

```
project/
├── backend/                  # Python FastAPI backend
│   ├── main.py              # Main API server with TTS endpoints
│   └── requirements.txt     # Python dependencies
├── src/                     # React frontend
│   ├── App.tsx             # Main UI component
│   ├── main.tsx            # React entry point
│   └── index.css           # Tailwind CSS styles
├── package.json            # Node.js dependencies
└── README.md              # This file
```

## Files Overview

### Backend Files

**`backend/main.py`**
- FastAPI server with CORS enabled
- `/models` endpoint - Returns available TTS voice models
- `/synthesize` endpoint - Converts text to speech and returns WAV audio
- Caches TTS models in memory for performance
- Handles temporary file cleanup automatically

**`backend/requirements.txt`**
- Lists all Python dependencies needed for the backend
- Includes FastAPI, Uvicorn, Coqui TTS, and supporting libraries

### Frontend Files

**`src/App.tsx`**
- Main React component with complete UI
- Speech recognition integration using Web Speech API
- Text input, voice model selection, and audio playback
- Handles API communication with backend
- Responsive design with Tailwind CSS

**`src/main.tsx`**
- React application entry point
- Mounts the App component to the DOM

**`src/index.css`**
- Tailwind CSS base styles and utilities

## Prerequisites

Before running the project, ensure you have the following installed:

### Backend Requirements
- **Python 3.8 or higher**
- **pip** (Python package manager)
- **espeak-ng** (for TTS synthesis)
  - Ubuntu/Debian: `sudo apt-get install espeak-ng`
  - macOS: `brew install espeak-ng`
  - Windows: Download from [espeak-ng releases](https://github.com/espeak-ng/espeak-ng/releases)

### Frontend Requirements
- **Node.js 18 or higher**
- **npm** (comes with Node.js)

## Installation & Setup

### Step 1: Install Backend Dependencies

```bash
cd backend
python -m venv venv
Windows: venv\Scripts\activate
pip install -r requirements.txt
```

**Note**: First-time installation of Coqui TTS may take several minutes as it downloads pre-trained models.

### Step 2: Install Frontend Dependencies

```bash
cd ..  # Return to project root
npm install
```

## Running the Application

You need to run both the backend and frontend servers simultaneously.

### Terminal 1: Start Backend Server

```bash
cd backend
Windows: venv\Scripts\activate
python main.py
```

Backend will start on: `http://localhost:8000`

You can verify it's running by visiting: `http://localhost:8000/models`

### Terminal 2: Start Frontend Server

```bash
npm run dev
```

Frontend will start on: `http://localhost:5173` (or another port if 5173 is busy)

## Usage

1. **Open the application** in your browser (usually `http://localhost:5173`)

2. **Enter Text** - You have two options:
   - Type or paste text directly into the text area
   - Click "Start Recording" to use voice recognition (Chrome/Edge recommended)

3. **Select Voice Model** - Choose from available voice models:
   - LJSpeech (Female) - High quality female voice
   - VCTK (Multi-speaker) - Multiple voice options
   - Jenny (Female - Fast) - Quick generation

4. **Convert to Speech** - Click the "Convert to Speech" button

5. **Listen & Download**:
   - Audio will play automatically
   - Use the audio player controls to replay
   - Click "Download" to save the audio file

## Available API Endpoints

### GET `/models`
Returns list of available TTS models

**Response:**
```json
{
  "models": [
    {
      "key": "ljspeech",
      "name": "LJSpeech (Female)",
      "type": "single_speaker"
    },
    ...
  ]
}
```

### POST `/synthesize`
Converts text to speech

**Request Body:**
```json
{
  "text": "Hello, this is a test",
  "model": "ljspeech",
  "speaker": null
}
```

**Response:** Audio file (WAV format)

## Browser Compatibility

- **Voice Recognition**: Works best in Chrome and Edge (uses Web Speech API)
- **Audio Playback**: Supported in all modern browsers
- **Text to Speech**: Works in all browsers (processed by backend)

## Troubleshooting

### Backend Issues

**Error: "espeak-ng not found"**
- Install espeak-ng (see Prerequisites section)

**Error: "Model download failed"**
- Check your internet connection
- Some models are large (100MB+) and may take time to download
- Models are cached after first download

**Error: Port 8000 already in use**
- Change the port in `backend/main.py` (last line): `uvicorn.run(app, host="0.0.0.0", port=8001)`
- Update the `API_BASE_URL` in `src/App.tsx` accordingly

### Frontend Issues

**Error: "Failed to fetch voice models"**
- Ensure backend is running on port 8000
- Check browser console for CORS errors
- Verify backend URL in `src/App.tsx`

**Speech Recognition Not Working**
- Use Chrome or Edge browser
- Grant microphone permissions when prompted
- Check that microphone is not in use by another application

## Development

### Building for Production

```bash
npm run build
```

This creates an optimized production build in the `dist` folder.

### Running Build Locally

```bash
npm run preview
```

## Technologies Used

### Frontend
- React 18
- TypeScript
- Vite (build tool)
- Tailwind CSS (styling)
- Lucide React (icons)
- Web Speech API (voice recognition)

### Backend
- Python 3.8+
- FastAPI (web framework)
- Uvicorn (ASGI server)
- Coqui TTS (text-to-speech engine)
- Pydantic (data validation)

## Performance Notes

- TTS models are cached in memory after first use
- First speech generation may take 5-10 seconds (model loading)
- Subsequent generations are much faster (1-3 seconds)
- Audio files are automatically cleaned up after serving

## License

This project is provided as-is for educational purposes.

## Support

For issues related to:
- **Coqui TTS**: Visit [Coqui TTS GitHub](https://github.com/coqui-ai/TTS)
- **FastAPI**: Visit [FastAPI Documentation](https://fastapi.tiangolo.com/)
- **React**: Visit [React Documentation](https://react.dev/)
