# from fastapi import FastAPI, HTTPException
# from fastapi.middleware.cors import CORSMiddleware
# from fastapi.responses import FileResponse
# from pydantic import BaseModel
# from TTS.api import TTS
# import tempfile
# import os
# from typing import Optional
# import logging

# logging.basicConfig(level=logging.INFO)
# logger = logging.getLogger(__name__)

# app = FastAPI(title="Text-to-Speech API")

# app.add_middleware(
#     CORSMiddleware,
#     allow_origins=["*"],
#     allow_credentials=True,
#     allow_methods=["*"],
#     allow_headers=["*"],
# )

# AVAILABLE_MODELS = {
#     "ljspeech": {
#         "name": "LJSpeech (Female)",
#         "model_name": "tts_models/en/ljspeech/tacotron2-DDC",
#         "type": "single_speaker"
#     },
#     "vctk": {
#         "name": "VCTK (Multi-speaker)",
#         "model_name": "tts_models/en/vctk/vits",
#         "type": "multi_speaker"
#     },
#     "jenny": {
#         "name": "Jenny (Female - Fast)",
#         "model_name": "tts_models/en/jenny/jenny",
#         "type": "single_speaker"
#     }
# }

# tts_cache = {}

# def get_tts_model(model_key: str):
#     if model_key not in tts_cache:
#         logger.info(f"Loading TTS model: {AVAILABLE_MODELS[model_key]['model_name']}")
#         tts_cache[model_key] = TTS(AVAILABLE_MODELS[model_key]["model_name"])
#         logger.info(f"Model loaded successfully: {model_key}")
#     return tts_cache[model_key]

# class SynthesizeRequest(BaseModel):
#     text: str
#     model: str = "ljspeech"
#     speaker: Optional[str] = None

# @app.get("/")
# def read_root():
#     return {"message": "Text-to-Speech API is running"}

# @app.get("/models")
# def get_models():
#     return {
#         "models": [
#             {
#                 "key": key,
#                 "name": info["name"],
#                 "type": info["type"]
#             }
#             for key, info in AVAILABLE_MODELS.items()
#         ]
#     }

# @app.post("/synthesize")
# def synthesize_speech(request: SynthesizeRequest):
#     try:
#         if not request.text or len(request.text.strip()) == 0:
#             raise HTTPException(status_code=400, detail="Text cannot be empty")

#         if request.model not in AVAILABLE_MODELS:
#             raise HTTPException(status_code=400, detail=f"Invalid model. Choose from: {list(AVAILABLE_MODELS.keys())}")

#         logger.info(f"Synthesizing speech with model: {request.model}")
#         tts = get_tts_model(request.model)

#         temp_file = tempfile.NamedTemporaryFile(delete=False, suffix=".wav")
#         temp_file.close()

#         model_info = AVAILABLE_MODELS[request.model]

#         if model_info["type"] == "multi_speaker" and request.speaker:
#             tts.tts_to_file(text=request.text, speaker=request.speaker, file_path=temp_file.name)
#         else:
#             tts.tts_to_file(text=request.text, file_path=temp_file.name)

#         logger.info(f"Audio file generated: {temp_file.name}")

#         def cleanup():
#             try:
#                 os.unlink(temp_file.name)
#                 logger.info(f"Cleaned up temporary file: {temp_file.name}")
#             except Exception as e:
#                 logger.error(f"Error cleaning up file: {e}")

#         return FileResponse(
#             temp_file.name,
#             media_type="audio/wav",
#             filename="speech.wav",
#             background=cleanup
#         )

#     except Exception as e:
#         logger.error(f"Error during synthesis: {str(e)}")
#         raise HTTPException(status_code=500, detail=str(e))

# if __name__ == "__main__":
#     import uvicorn
#     uvicorn.run(app, host="0.0.0.0", port=8000)




# from fastapi import FastAPI, HTTPException
# from fastapi.middleware.cors import CORSMiddleware
# from fastapi.responses import FileResponse
# from pydantic import BaseModel
# from gtts import gTTS  # Change this
# import tempfile
# import os
# from typing import Optional
# import logging

# # ... rest of your code ...
# logging.basicConfig(level=logging.INFO)
# logger = logging.getLogger(__name__)

# app = FastAPI(title="Text-to-Speech API")

# app.add_middleware(
#     CORSMiddleware,
#     allow_origins=["*"],
#     allow_credentials=True,
#     allow_methods=["*"],
#     allow_headers=["*"],
# )

# AVAILABLE_MODELS = {
#     "ljspeech": {
#         "name": "LJSpeech (Female)",
#         "model_name": "tts_models/en/ljspeech/tacotron2-DDC",
#         "type": "single_speaker"
#     },
#     "vctk": {
#         "name": "VCTK (Multi-speaker)",
#         "model_name": "tts_models/en/vctk/vits",
#         "type": "multi_speaker"
#     },
#     "jenny": {
#         "name": "Jenny (Female - Fast)",
#         "model_name": "tts_models/en/jenny/jenny",
#         "type": "single_speaker"
#     }
# }

# tts_cache = {}

# def get_tts_model(model_key: str):
#     if model_key not in tts_cache:
#         logger.info(f"Loading TTS model: {AVAILABLE_MODELS[model_key]['model_name']}")
#         tts_cache[model_key] = TTS(AVAILABLE_MODELS[model_key]["model_name"])
#         logger.info(f"Model loaded successfully: {model_key}")
#     return tts_cache[model_key]

# class SynthesizeRequest(BaseModel):
#     text: str
#     model: str = "ljspeech"
#     speaker: Optional[str] = None

# @app.get("/")
# def read_root():
#     return {"message": "Text-to-Speech API is running"}

# @app.get("/models")
# def get_models():
#     return {
#         "models": [
#             {
#                 "key": key,
#                 "name": info["name"],
#                 "type": info["type"]
#             }
#             for key, info in AVAILABLE_MODELS.items()
#         ]
#     }

# @app.post("/synthesize")
# def synthesize_speech(request: SynthesizeRequest):
#     try:
#         if not request.text or len(request.text.strip()) == 0:
#             raise HTTPException(status_code=400, detail="Text cannot be empty")

#         logger.info(f"Synthesizing speech with gTTS")
        
#         temp_file = tempfile.NamedTemporaryFile(delete=False, suffix=".mp3")
#         temp_file.close()

#         # Simple gTTS implementation
#         tts = gTTS(text=request.text, lang='en')
#         tts.save(temp_file.name)

#         logger.info(f"Audio file generated: {temp_file.name}")

#         def cleanup():
#             try:
#                 os.unlink(temp_file.name)
#             except Exception as e:
#                 logger.error(f"Error cleaning up file: {e}")

#         return FileResponse(
#             temp_file.name,
#             media_type="audio/mp3",
#             filename="speech.mp3",
#             background=cleanup
#         )

#     except Exception as e:
#         logger.error(f"Error during synthesis: {str(e)}")
#         raise HTTPException(status_code=500, detail=str(e))




#working 1 voice

# from fastapi import FastAPI, HTTPException
# from fastapi.middleware.cors import CORSMiddleware
# from fastapi.responses import FileResponse
# from pydantic import BaseModel
# from gtts import gTTS
# import tempfile
# import os
# from typing import Optional
# import logging
# import traceback  # Add this


# logging.basicConfig(level=logging.INFO)
# logger = logging.getLogger(__name__)


# app = FastAPI(title="Text-to-Speech API")


# app.add_middleware(
#     CORSMiddleware,
#     allow_origins=["*"],
#     allow_credentials=True,
#     allow_methods=["*"],
#     allow_headers=["*"],
# )


# AVAILABLE_MODELS = {
#     "en-us": {
#         "name": "English (US)",
#         "lang": "en",
#         "tld": "com",
#         "type": "single_speaker"
#     },
#     "en-uk": {
#         "name": "English (UK)",
#         "lang": "en",
#         "tld": "co.uk",
#         "type": "single_speaker"
#     },
#     "en-au": {
#         "name": "English (Australia)",
#         "lang": "en",
#         "tld": "com.au",
#         "type": "single_speaker"
#     }
# }


# class SynthesizeRequest(BaseModel):
#     text: str
#     model: str = "en-us"
#     speaker: Optional[str] = None


# @app.get("/")
# def read_root():
#     return {"message": "Text-to-Speech API is running"}


# @app.get("/models")
# def get_models():
#     return {
#         "models": [
#             {
#                 "key": key,
#                 "name": info["name"],
#                 "type": info["type"]
#             }
#             for key, info in AVAILABLE_MODELS.items()
#         ]
#     }


# @app.post("/synthesize")
# def synthesize_speech(request: SynthesizeRequest):
#     try:
#         # Add detailed logging
#         logger.info(f"Received request - Text length: {len(request.text)}, Model: {request.model}")
#         logger.info(f"Text content: '{request.text[:100]}'")  # Log first 100 chars
        
#         # Validate text
#         if not request.text:
#             raise HTTPException(status_code=400, detail="Text field is missing")
        
#         if not request.text.strip():
#             raise HTTPException(status_code=400, detail="Text cannot be empty or whitespace only")

#         if request.model not in AVAILABLE_MODELS:
#             raise HTTPException(status_code=400, detail=f"Invalid model. Choose from: {list(AVAILABLE_MODELS.keys())}")

#         logger.info(f"Synthesizing speech with model: {request.model}")
        
#         model_info = AVAILABLE_MODELS[request.model]
        
#         # Create temporary file
#         temp_file = tempfile.NamedTemporaryFile(delete=False, suffix=".mp3")
#         temp_file.close()

#         # Generate speech with gTTS
#         logger.info(f"Creating gTTS object with lang={model_info['lang']}, tld={model_info['tld']}")
#         tts = gTTS(
#             text=request.text.strip(),  # Strip whitespace
#             lang=model_info["lang"],
#             tld=model_info["tld"],
#             slow=False
#         )
        
#         logger.info(f"Saving audio to {temp_file.name}")
#         tts.save(temp_file.name)
        
#         # Verify file was created
#         if not os.path.exists(temp_file.name) or os.path.getsize(temp_file.name) == 0:
#             raise Exception("Audio file was not created or is empty")

#         logger.info(f"Audio file generated successfully: {temp_file.name} ({os.path.getsize(temp_file.name)} bytes)")

#         def cleanup():
#             try:
#                 if os.path.exists(temp_file.name):
#                     os.unlink(temp_file.name)
#                     logger.info(f"Cleaned up temporary file: {temp_file.name}")
#             except Exception as e:
#                 logger.error(f"Error cleaning up file: {e}")

#         return FileResponse(
#             temp_file.name,
#             media_type="audio/mp3",
#             filename="speech.mp3",
#             background=cleanup
#         )

#     except HTTPException:
#         raise
#     except Exception as e:
#         # Log full error with traceback
#         logger.error(f"Error during synthesis: {str(e)}")
#         logger.error(f"Traceback: {traceback.format_exc()}")
#         raise HTTPException(status_code=500, detail=f"Synthesis error: {str(e)}")


# if __name__ == "__main__":
#     import uvicorn
#     uvicorn.run(app, host="0.0.0.0", port=8000)


from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from pydantic import BaseModel
import pyttsx3
import tempfile
import os
from typing import Optional
import logging
import traceback

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(title="Text-to-Speech API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

def get_voice_models():
    engine = pyttsx3.init()
    voices = engine.getProperty('voices')
    model_map = {}
    for idx, v in enumerate(voices):
        model_map[str(idx)] = {
            'name': v.name,
            'id': v.id,
            'gender': getattr(v, 'gender', 'Unknown'),
            'lang': getattr(v, 'languages', [''])[0] if hasattr(v, 'languages') else '',
            'type': 'system'
        }
    return model_map

AVAILABLE_MODELS = get_voice_models()

class SynthesizeRequest(BaseModel):
    text: str
    model: str = "0"
    rate: Optional[int] = None
    speaker: Optional[str] = None

@app.get("/")
def read_root():
    return {"message": "Text-to-Speech API is running"}

@app.get("/models")
def get_models():
    return {
        "models": [
            {
                "key": key,
                "name": value["name"],
                "gender": value["gender"],
                "lang": value["lang"],
                "type": value["type"]
            }
            for key, value in AVAILABLE_MODELS.items()
        ]
    }

@app.post("/synthesize")
def synthesize_speech(request: SynthesizeRequest):
    try:
        logger.info(f"Received request - Text: '{request.text.strip()}', Model: '{request.model}', Rate: '{request.rate}'")
        if not request.text or not request.text.strip():
            raise HTTPException(status_code=400, detail="Text cannot be empty or whitespace only")
        if request.model not in AVAILABLE_MODELS:
            raise HTTPException(status_code=400, detail=f"Invalid model. Choose from: {list(AVAILABLE_MODELS.keys())}")

        temp_file = tempfile.NamedTemporaryFile(delete=False, suffix=".wav")
        temp_file.close()

        engine = pyttsx3.init()
        voice_id = AVAILABLE_MODELS[request.model]['id']
        engine.setProperty('voice', voice_id)
        # Set rate
        if request.rate is not None:
            # Use the provided rate, otherwise skip (default OS value)
            engine.setProperty('rate', request.rate)
        engine.save_to_file(request.text.strip(), temp_file.name)
        engine.runAndWait()

        if not os.path.exists(temp_file.name) or os.path.getsize(temp_file.name) == 0:
            raise Exception("Audio file was not created or is empty")

        def cleanup():
            try:
                if os.path.exists(temp_file.name):
                    os.unlink(temp_file.name)
                    logger.info(f"Cleaned up temporary file: {temp_file.name}")
            except Exception as e:
                logger.error(f"Error cleaning up file: {e}")

        return FileResponse(
            temp_file.name,
            media_type="audio/wav",
            filename="speech.wav",
            background=cleanup
        )

    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error during synthesis: {str(e)}")
        logger.error(f"Traceback: {traceback.format_exc()}")
        raise HTTPException(status_code=500, detail=f"Synthesis error: {str(e)}")
