
import { useState, useEffect, useRef } from 'react';
import { Mic, MicOff, Volume2, Download, Loader2 } from 'lucide-react';

interface VoiceModel {
  key: string;
  name: string;
  gender: string;
  lang: string;
  type: string;
}

function App() {
  const [text, setText] = useState('');
  const [isRecording, setIsRecording] = useState(false);
  const [isLoading, setIsLoading] = useState(false);
  const [models, setModels] = useState<VoiceModel[]>([]);
  const [selectedModel, setSelectedModel] = useState<string>('');
  const [audioUrl, setAudioUrl] = useState<string | null>(null);
  const [error, setError] = useState<string | null>(null);

  const recognitionRef = useRef<any>(null);
  const audioRef = useRef<HTMLAudioElement>(null);
  const API_BASE_URL = 'http://localhost:8000';

  const [rate, setRate] = useState<number>(150); // default: 150 (pyttsx3 default is 200, 100 slower, 250 faster)


  useEffect(() => {
    fetchModels();
    initializeSpeechRecognition();
  }, []);

  useEffect(() => {
    if (models.length && !selectedModel) {
      setSelectedModel(models[0].key);
    }
  }, [models]);

  const fetchModels = async () => {
    try {
      const response = await fetch(`${API_BASE_URL}/models`);
      const data = await response.json();
      setModels(data.models);
    } catch (err) {
      setError('Failed to fetch voice models. Make sure the backend is running.');
    }
  };

  const initializeSpeechRecognition = () => {
    // Only supported in Chrome and some Chromium browsers.
    if ('webkitSpeechRecognition' in window || 'SpeechRecognition' in window) {
      const SpeechRecognition =
        (window as any).webkitSpeechRecognition || (window as any).SpeechRecognition;
      recognitionRef.current = new SpeechRecognition();
      recognitionRef.current.continuous = true;
      recognitionRef.current.interimResults = true;
      recognitionRef.current.lang = 'en-US';

      recognitionRef.current.onresult = (event: any) => {
        let interimTranscript = '';
        let finalTranscript = '';
        for (let i = event.resultIndex; i < event.results.length; i++) {
          const transcript = event.results[i][0].transcript;
          if (event.results[i].isFinal) {
            finalTranscript += transcript + ' ';
          } else {
            interimTranscript += transcript;
          }
        }
        if (finalTranscript) {
          setText(prev => prev + finalTranscript);
        }
      };

      recognitionRef.current.onerror = (event: any) => {
        // Most common errors: "network", "no-speech", "not-allowed", "aborted"
        let userMessage = 'Speech recognition error: ' + event.error;
        if (event.error === 'network') {
          userMessage +=
            '. Make sure you have internet connectivity and you are using Chrome (or compatible browser).';
        }
        if (event.error === 'not-allowed') {
          userMessage +=
            '. Please allow microphone access in browser permissions.';
        }
        setError(userMessage);
        setIsRecording(false);
      };

      recognitionRef.current.onend = () => {
        setIsRecording(false);
      };
    } else {
      setError('Speech recognition is not supported in your browser. Use Google Chrome for best compatibility.');
    }
  };

  const toggleRecording = () => {
    if (!recognitionRef.current) {
      setError('Speech recognition is not supported in your browser.');
      return;
    }
    if (isRecording) {
      recognitionRef.current.stop();
      setIsRecording(false);
    } else {
      setError(null);
      recognitionRef.current.start();
      setIsRecording(true);
    }
  };

  const convertToSpeech = async () => {
    if (!text.trim()) {
      setError('Please enter some text first.');
      return;
    }
    setIsLoading(true);
    setError(null);
    setAudioUrl(null);

    try {
     const response = await fetch(`${API_BASE_URL}/synthesize`, {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify({ text: text, model: selectedModel, rate: rate }), // pass rate!
});

      if (!response.ok) {
        const errorData = await response.json();
        throw new Error(errorData.detail || 'Failed to synthesize speech');
      }
      const blob = await response.blob();
      const url = URL.createObjectURL(blob);
      setAudioUrl(url);
      audioRef.current?.load();
      audioRef.current?.play();
    } catch (err: any) {
      setError(
        err.message ||
          'Failed to convert text to speech. Make sure the backend is running.'
      );
    } finally {
      setIsLoading(false);
    }
  };

  const downloadAudio = () => {
    if (audioUrl) {
      const a = document.createElement('a');
      a.href = audioUrl;
      a.download = 'speech.wav';
      document.body.appendChild(a);
      a.click();
      document.body.removeChild(a);
    }
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-50 to-slate-100 py-12 px-4">
      <div className="max-w-3xl mx-auto">
        <div className="bg-white rounded-2xl shadow-xl p-8">
          <div className="text-center mb-8">
            <h1 className="text-4xl font-bold text-gray-800 mb-2">
              Text to Speech Converter
            </h1>
            <p className="text-gray-600">
              Type, speak, or paste your text and convert it to speech
            </p>
          </div>

          {error && (
            <div className="mb-6 p-4 bg-red-50 border border-red-200 rounded-lg text-red-700">
              {error}
            </div>
          )}

          <div className="space-y-6">
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-2">
                Your Text
              </label>
              <textarea
                value={text}
                onChange={e => setText(e.target.value)}
                placeholder="Type or use voice recording..."
                className="w-full h-48 px-4 py-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent resize-none transition-all"
              />
            </div>

            <div className="flex gap-3">
              <button
                onClick={toggleRecording}
                className={`flex-1 flex items-center justify-center gap-2 px-6 py-3 rounded-lg font-medium transition-all ${
                  isRecording
                    ? 'bg-red-500 hover:bg-red-600 text-white'
                    : 'bg-blue-500 hover:bg-blue-600 text-white'
                }`}
              >
                {isRecording ? (
                  <>
                    <MicOff className="w-5 h-5" />
                    Stop Recording
                  </>
                ) : (
                  <>
                    <Mic className="w-5 h-5" />
                    Start Recording
                  </>
                )}
              </button>
              <button
                onClick={() => setText('')}
                className="px-6 py-3 border border-gray-300 rounded-lg font-medium text-gray-700 hover:bg-gray-50 transition-all"
              >
                Clear
              </button>
            </div>

            <div>
              <label className="block text-sm font-medium text-gray-700 mb-2">
                Voice Model
              </label>
              <select
                value={selectedModel}
                onChange={e => setSelectedModel(e.target.value)}
                className="w-full px-4 py-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
              >
                {models.map(model => (
                  <option key={model.key} value={model.key}>
                    {model.name} {model.gender ? `(${model.gender})` : ''}
                  </option>
                ))}
              </select>
            </div>

            <div>
  <label className="block text-sm font-medium text-gray-700 mb-2">
    Speaking Speed
  </label>
  <input
    type="range"
    min={80}
    max={250}
    value={rate}
    onChange={(e) => setRate(Number(e.target.value))}
    className="w-full"
  />
  <div className="text-xs text-gray-600 mt-1">
    {rate} (Lower = slower, Higher = faster)
  </div>
</div>


            <button
              onClick={convertToSpeech}
              disabled={isLoading || !text.trim()}
              className="w-full flex items-center justify-center gap-2 px-6 py-4 bg-green-500 hover:bg-green-600 text-white rounded-lg font-medium disabled:opacity-50 disabled:cursor-not-allowed transition-all"
            >
              {isLoading ? (
                <>
                  <Loader2 className="w-5 h-5 animate-spin" />
                  Converting...
                </>
              ) : (
                <>
                  <Volume2 className="w-5 h-5" />
                  Convert to Speech
                </>
              )}
            </button>

            {audioUrl && (
              <div className="space-y-4 p-6 bg-gray-50 rounded-lg">
                <div className="flex items-center justify-between">
                  <span className="text-sm font-medium text-gray-700">
                    Audio Player
                  </span>
                  <button
                    onClick={downloadAudio}
                    className="flex items-center gap-2 px-4 py-2 bg-blue-500 hover:bg-blue-600 text-white rounded-lg text-sm font-medium transition-all"
                  >
                    <Download className="w-4 h-4" />
                    Download
                  </button>
                </div>
                <audio ref={audioRef} controls className="w-full">
                  <source src={audioUrl} type="audio/wav" />
                  Your browser does not support the audio element.
                </audio>
              </div>
            )}
          </div>
        </div>
        <div className="mt-6 text-center text-sm text-gray-600">
          <p>Make sure the Python backend is running on port 8000</p>
          <p className="mt-2">
            Speech-to-text works only in Chrome and requires internet + microphone
            permissions.
          </p>
        </div>
      </div>
    </div>
  );
}

export default App;
