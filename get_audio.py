from mutagen import File
import os
import requests

def download_audio(url,local):
    responce = requests.get(url)
    if responce is not None:
        with open(local,'wb')as f:
            f.write(responce.content)
        return local
    else:
        print(f"i cant download it bro")

def get_audio_duration(url):
    try:
        audio = File(url)
        if audio is not None and hasattr(audio.info, 'length'):
            minutes = audio.info.length
            duration = minutes / 60
            return duration
        else:
            return None
    except Exception as e:
        print(f"Cannot process audio file: {e}")
        return None

audio_url = "https://smsgo.uz/recording/bridge_rec_e6f2d608-93ae-4a95-8719-06bbf5fc93b4.wav"
local = "downloaded.wav"

try:
    downloaded_file = download_audio(audio_url,local)
    minutes = get_audio_duration(downloaded_file)
    if minutes is not None:
        print(f"{local} File size is:{minutes:.2f}")
    else:
        print(f"i cant bro")
except Exception as e:
    print(f"wtf** bro {e}")
    
finally:
	if os.path.exists(local):
		os.remove(local)
