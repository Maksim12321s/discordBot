from AudioInstaller.AudioInstaller import AudioManager
import discord
import settings as s

class MusicManager:
    def __init__(self, manager : AudioManager):
        self.query = []
        self.currentTrack = None
        self.nextTrack = None
        self.manager = manager
    async def Play(self,message : discord.Message):
        if message.author.voice:
            video_url = message.content.split(" ")[1]
            filename = self.manager.InstallAudio(video_url)
        if message.guild.voice_client is None:
            channel = message.author.voice.channel
            con = await channel.connect(reconnect= True,timeout=60)
        else: 
            con = message.guild.voice_client
        path = s.AUDIO_PATH + filename
        self.query.append(path)
        await self.PlayNext(message)
        return
    
    async def PlayNext(self, message : discord.Message):
        con = message.guild.voice_client
        print(con.is_paused())
        if not con.is_playing():
            if len(self.query) > 0:
                source = discord.FFmpegPCMAudio(self.query.pop())
                con.play(source,after=lambda e: self.PlayNext(message))
    async def Skip(self, message: discord.Message):
        con = message.guild.voice_client
        if len(self.query) > 0:
                con.stop()
                source = discord.FFmpegPCMAudio(self.query.pop())
                con.play(source,after=lambda e: self.PlayNext(message))

    async def Stop(self,message: discord.Message):
        con = message.guild.voice_client
        if con is None:
            return
        if con.is_playing():
            con.pause()
            return await message.channel.send("На паузе")
        else:
            await message.channel.send("Уже на паузе")

    async def Resume(self,message: discord.Message):
        con = message.guild.voice_client
        if con is None:
            return 
        if con.is_paused():
            con.resume()
            return await message.channel.send("Возобновлено")
        else:
            return await message.channel.send("Уже играет")

    