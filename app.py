
import streamlit as st
import av

from streamlit_webrtc import webrtc_streamer
from Volume_Control import process_frame

st.set_page_config(
    page_title="Hand Gesture Volume Control",
    page_icon="🎵",
    layout="wide"
)

st.title("🎵 Hand Gesture Volume Control")

st.write("Control your laptop/Phone volume using hand gestures.")


def video_callback(frame):

    image = frame.to_ndarray(format="bgr24")

    image = process_frame(image)

    return av.VideoFrame.from_ndarray(
        image, format="bgr24"
    )


webrtc_streamer(
    key="volume-control",
    video_frame_callback=video_callback,
    media_stream_constraints={
        "video": True,
        "audio": False
    },
    async_processing=False
)

st.subheader("Instructions")

st.write("🖐️ Separate your fingers to increase volume.")
st.write("🤏 Bring your fingers closer to decrease volume.")

st.caption("Powered by OpenCV, MediaPipe and PyAutoGUI")
