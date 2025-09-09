import os
import time
from Logger import LogAudio

SUPPORTED_FORMATS = (".mp3", ".wav")

def list_audio_files(folder):
    return [f for f in os.listdir(folder) if f.lower().endswith(SUPPORTED_FORMATS)]

def simulate_listen(filename):
    duration = input(f"  ⏱ Dinləmə müddəti (saniyə) yazın: ")
    try:
        duration = float(duration)
        print(f"  🎶 {filename} {duration} saniyə dinlənilir...")
        time.sleep(1)
        return duration
    except ValueError:
        print(" Düzgün rəqəm daxil edin.")
        return 0

def main():
    folder = "Music"
    files = list_audio_files(folder)

    if not files:
        print(" Audio fayllar tapılmadı.")
        return

    logger = LogAudio()

    while True:
        print("\n🎵 Mövcud audio fayllar:")
        for idx, file in enumerate(files):
            print(f"{idx+1}. {file}")

        choice = input("Fayl seç (q çıxmaq üçün): ")

        if choice.lower() == 'q':
            break

        try:
            index = int(choice) - 1
            if 0 <= index < len(files):
                selected_file = files[index]
                logger.log_open(selected_file)
                seconds = simulate_listen(selected_file)
                logger.log_listen(selected_file, seconds)
            else:
                print("⚠️ Yanlış seçim.")
        except ValueError:
            print("⚠️ Rəqəm daxil edin.")

    logger.summary()

if __name__ == "__main__":
    main()
