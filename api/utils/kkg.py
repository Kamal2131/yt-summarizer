from youtube_transcript_api import YouTubeTranscriptApi

video_id = "dQw4w9WgXcQ"  # Replace with any valid YouTube video ID

try:
    ytt_api = YouTubeTranscriptApi()
    fetched_transcript = ytt_api.fetch(video_id)  # ✅ use fetch instead of get_transcript
    full_text = " ".join([entry['text'] for entry in fetched_transcript.to_raw_data()])
    print(full_text)
except Exception as e:
    print("Error:", str(e))
