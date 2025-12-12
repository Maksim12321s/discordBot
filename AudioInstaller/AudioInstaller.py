import os
import yt_dlp
import settings as s


class AudioManager(yt_dlp.YoutubeDL):
    def __init__(self,ydl):
        super().__init__(ydl)
    
    def InstallAudio(self,video_url):
        try:
            info = self.extract_info(download=False,url=video_url)
            title = info['id']+'.webm'
            if os.path.isfile(path= s.AUDIO_PATH + title):
                return title
            self.download(url_list=[video_url])
            print(f'{title} is installed in media.')
            return title
        except Exception as e:
            print(f'Exception: {e}')
            return None
        
    def ClearAllMedia(self,dir):
        if not os.path.isdir(dir):
            print(f"Error: '{dir}' is not a valid directory.")
            return
        
        for filename in os.listdir(dir):
            file_path = os.path.join(dir, filename)
            if os.path.isfile(file_path):
                try:
                    os.remove(file_path)
                except OSError as e:
                    print(f"Error removing file {file_path}: {e}")
            else:
                print(f"Skipping non-file item: {file_path}")


    def DeleteAudio(self, dir, file):
        try:
            if os.path.isdir(dir):
                filePath = os.path.join(dir,file)
                os.remove(filePath)
            else:
                print(f"Invalid dir path: {dir}")
        except Exception as e:
            print(f'Exception: {e}')
    
    def IfExists(self,title):
        return os.path.exists(title)