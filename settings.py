import os


FFMPEG_PATH = "/usr/bin/ffmpeg"
DB_PATH = "/home/maksim/discordBOT/Mybot/DB/"

PROJECT_PATH = os.path.dirname(os.path.abspath(__file__))
AUDIO_PATH = PROJECT_PATH + "/media/"
VOICE_PATH = PROJECT_PATH + "/voices/"
COMMAND_PREFIX = "!"


BAN_LIST = ["дот","док","dok","dot","потужно","дoт","dоta"]


VOICES = {
    "bruh": "bruh.webm",
    "sisi":"sisi.webm",
    "MongolSong":"SingSong.webm",
    "blya": "Pravolbno.webm",
    "sosi": "sosiHuy.webm"
}


NIGGA_COUNT = 0

BD = {
    "name":"BotDB.db"
}
ydl_opts = {
    'quiet': True,
    'noplaylist': True,
    'merge_output_format': 'mp3',  
    'format':'bestaudio/best',
    'ffmpeg_location': FFMPEG_PATH,
    'outtmpl': PROJECT_PATH + '/media/%(id)s.%(ext)s'
}  