import whisper
import json
import os

# --- Setup ---
# Output folder ko banao, agar nahi hai toh
os.makedirs("jsons", exist_ok=True)

# Model Load karna
model = whisper.load_model("large-v2")
print("Whisper Model Loaded.")

# 'audios' folder se files ki list nikalna
audios = os.listdir("audios")
# ---

print(f"\n--- Starting Transcription for {len([f for f in audios if f.endswith('.mp3')])} files ---")

for audio in audios: 
    # Sirf woh files process karo jiske naam mein '_' aur '.mp3' ho
    if audio.endswith('.mp3') and "_" in audio:
        
        # File name se data nikalna 
        number = audio.split("_")[0]
        # Bacha hua hissa (title) aur .mp3 extension hatao
        title = audio.split("_", 1)[1].rsplit('.', 1)[0] 
        
        print(f"\n Processing File No. {number}, Title: {title}")
        
        # 1. Transcription 
        # Tumhari file English mein hai, isliye 'en' rakha hai.
        result = model.transcribe(
            audio=f"audios/{audio}", 
            language="en"
            # original code mein 'task="translate"' tha, usse yahaan se hata diya hai.
        )
        
        # 2. Chunks banana
        chunks = []
        for segment in result["segments"]:
            chunks.append({
                "number": number, 
                "title": title, 
                "start": segment["start"], 
                "end": segment["end"], 
                "text": segment["text"]
            })
        
        # 3. Final Output Structure (Chunks + Full Text)
        chunks_with_metadata = {
            "chunks": chunks, 
            "full_text": result["text"] # 'text' key se poora transcription aayega
        }

        # 4. JSON file mein save karna
        output_filename = f"{audio}.json"
        output_path = os.path.join("jsons", output_filename)
        
        with open(output_path, "w", encoding='utf-8') as f:
            json.dump(chunks_with_metadata, f, ensure_ascii=False, indent=4)
        
        print(f"Data saved successfully to: {output_path}")

print("\n--- Process Complete. Check the 'jsons' folder. ---")