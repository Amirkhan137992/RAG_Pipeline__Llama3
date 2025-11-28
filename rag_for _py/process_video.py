import os 
import subprocess

# Output folder banao
os.makedirs("audios", exist_ok=True) 

# Video files ki list nikal lo
files = os.listdir("videos") 

print("--- Simple Audio Extraction Started ---")

# Counter shuru karo
file_count = 0 

for file in files: 
    # Counter ko badhaao
    file_count += 1
    
    # 1. Output MP3 file ka naam set karna
    base_name = file.rsplit('.', 1)[0]
    
    # Naya Naam: File number + original name
    output_name = f"{file_count}_{base_name}.mp3"
    
    print(f"\n Processing {file_count}/{len(files)}: {file}") # Total files bhi dikhayega
    
    # 2. FFmpeg command ko chalao
    subprocess.run([
        "ffmpeg", 
        "-i", "videos/" + file,      # Input path: videos/file_name.mp4
        "-vn",                             # Flag: Video chhod do (V-No)       
        "audios/" + output_name      # Output path: audios/file_name.mp3
    ])
    
    print(f"Finished: {output_name}")
        
print("\n---")
print("Process Complete. Check 'audios' folder.")



                                    
                   