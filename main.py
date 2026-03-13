import whisper
import os

def extract_transcript_from_local_video(video_path, output_filename="lesson_2.txt"):
    try:
        current_dir = os.path.dirname(os.path.abspath(__file__))
        print("Loading model (this might take a while)...")
        model = whisper.load_model("medium", download_root=current_dir) 
        
        print("Transcribing audio...")
        
        result = model.transcribe(video_path)
        
        
        with open(output_filename, "w", encoding="utf-8") as file:
            file.write(result["text"])
            
        print(f"✅ Transcript successfully saved to {output_filename}")
        
    except Exception as e:
        print(f"❌ An error occurred: {e}")

video_file = "lesson_2.mp4"
extract_transcript_from_local_video(video_file)