import streamlit as st
from streamlit_webrtc import webrtc_streamer, AudioProcessorBase
from streamlit_webrtc import RTCConfiguration
import numpy as np
import requests
import av
import tempfile
import wave


rtc_config = RTCConfiguration({
    "iceServers": [
        {"urls": ["stun:stun.l.google.com:19302"]},
        {
            "urls": "turn:openrelay.metered.ca:80",
            "username": "openrelayproject",
            "credential": "openrelayproject"
        }
    ]
})

st.title("🎙️ Live Voice Fraud Detection")

API_URL = "http://localhost:8000/analyze-chunk"

class AudioProcessor(AudioProcessorBase):
    def __init__(self):
        self.buffer = []

    def recv(self, frame: av.AudioFrame) -> av.AudioFrame:
        audio = frame.to_ndarray()
        self.buffer.append(audio)

        # Process every ~2 seconds
        if len(self.buffer) > 20:
            audio_data = np.concatenate(self.buffer, axis=1)

            # Save temp wav
            with tempfile.NamedTemporaryFile(delete=False, suffix=".wav") as f:
                with wave.open(f.name, 'wb') as wf:
                    wf.setnchannels(1)
                    wf.setsampwidth(2)
                    wf.setframerate(16000)
                    wf.writeframes(audio_data.tobytes())

                files = {"file": open(f.name, "rb")}
                try:
                    response = requests.post(API_URL, files=files)
                    result = response.json()
                    st.write("🔴 Live Result:", result)
                except:
                    st.write("Error connecting to backend")

            self.buffer = []

        return frame


webrtc_streamer(
    key="live-audio",
    audio_processor_factory=AudioProcessor,
    media_stream_constraints={"audio": True, "video": False},
    rtc_configuration=rtc_config,
    async_processing=True,
)