"""
Media Downloader - Instant Web Version!
=====================================
RUN THIS NOW - NO BUILD NEEDED!

1. Go to: https://share.streamlit.io
2. Sign in with Google/GitHub (FREE)
3. Upload this file
4. Your app is LIVE!

OR run locally:
pip install streamlit yt-dlp
streamlit run web_downloader.py
"""

import streamlit as st
import os
from yt_dlp import YoutubeDL

st.set_page_config(page_title="Media Downloader", page_icon="")

st.title("Media Downloader")
st.markdown("Download videos from YouTube, Facebook, TikTok, Instagram, Twitter")

url = st.text_input("Paste Media URL:", placeholder="https://youtube.com/watch?v=...")

quality = st.selectbox("Quality", ["Best", "1080p", "720p", "480p", "360p", "Audio only"])

folder = st.text_input("Download Folder:", os.path.expanduser("~/Downloads"))

if st.button("Download"):
    if not url:
        st.warning("Please enter a URL!")
    else:
        with st.spinner("Downloading..."):
            try:
                opts = {'outtmpl': os.path.join(folder, '%(title)s.%(ext)s')}
                
                if quality == "Audio only":
                    opts['format'] = 'bestaudio'
                    opts['postprocessors'] = [{'key': 'FFmpegExtractAudio', 'preferredcodec': 'mp3'}]
                elif quality == "1080p":
                    opts['format'] = 'bestvideo[height<=1080]+bestaudio'
                elif quality == "720p":
                    opts['format'] = 'bestvideo[height<=720]+bestaudio'
                elif quality == "480p":
                    opts['format'] = 'bestvideo[height<=480]+bestaudio'
                elif quality == "360p":
                    opts['format'] = 'bestvideo[height<=360]+bestaudio'
                
                with YoutubeDL(opts) as ydl:
                    info = ydl.extract_info(url, download=False)
                    st.info(f"Title: {info.get('title', 'Unknown')[:50]}")
                    ydl.download([url])
                    
                st.success("Download complete!")
            except Exception as e:
                st.error(f"Error: {str(e)[:100]}")

st.markdown("---")
st.caption("Supports: YouTube, Facebook, TikTok, Instagram, Twitter/X")