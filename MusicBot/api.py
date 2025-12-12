import discord
import settings as s
from AudioInstaller.AudioInstaller import AudioManager
from BDManager.BDManager import ValheimBDManager
import datetime

BDManager = ValheimBDManager(s.DB_PATH + s.BD["name"])


async def Hello(message: discord.Message):
    return await message.channel.send(f"hello {message.author.nick}!")


async def NiggaCount(message: discord.Message):
    return await message.channel.send(f"Всего было написано слово нигер {BDManager.GetNiggaCount()} раз.")

async def Voice(message: discord.Message):
    if message.author.voice:
        voice = message.content.split(" ")[1]
        if voice == "--help":
            return await message.channel.send(f'Слоняра ебаная не тупи, сука: bruh, sisi, MongolSong, blya, sosi')
        if message.guild.voice_client is None:
            channel = message.author.voice.channel
            con = await channel.connect(reconnect= True,timeout=60)
        else: 
            con = message.guild.voice_client
            print(con)
        source = discord.FFmpegPCMAudio(s.VOICE_PATH + s.VOICES[voice])
        con.play(source)
        return 
    
async def Disconnect(message: discord.Message):
    con = message.guild.voice_client
    if con == None:
        return await message.channel.send("Я и так не в канале, даун")
    else:
        await con.disconnect()
        return await message.channel.send("Отключен")



async def ValheimPortals(message: discord.Message):
    params = message.content.split(' ')
    if(len(params) == 0):
        return await message.channel.send("Неправльные параметры. --help для списка параметров")
    elif(params[1] == "--help"):
        return await message.channel.send("У команды есть следующие параметры \n add 'имя' \n del 'имя' \n --list \n isExist имя - существует ли такой портал \n --count - выводит количество порталов")
    elif(params[1] == "add"):
        if len(params) != 3:
            return await message.channel.send("Неправльные параметры. --help для списка параметров")
        BDManager.AddPortal(params[2])
        return await message.channel.send(f"Портал с именем {params[2]} добавлен")
    elif(params[1] == "del"):
        if len(params) != 3:
            return await message.channel.send("Неправльные параметры. --help для списка параметров")
        BDManager.DeletePortal(params[2])
        return await message.channel.send(f"Портал с именем {params[2]} удален")
    elif(params[1] == "--list"):
        if len(params) != 2:
            return await message.channel.send("Неправльные параметры. --help для списка параметров")
        portals = BDManager.GetAllPortals()
        s = 'Названия существующих порталов:\n'
        for i in portals:
            s += i[0] + '\n'
        return await message.channel.send(s)
    elif params[1] == "isExist":
        if len(params) != 3:
            return await message.channel.send("Неправльные параметры. --help для списка параметров")
        e = BDManager.IsPortalExist(params[2])
        if e:
            return await message.channel.send(f"Портал с именем {params[2]} существует.")
        else:
            return await message.channel.send(f"Портала с именем {params[2]} не существует.")

async def SecretCommand(message : discord.Message):
    params = message.content.split(' ')
    if len(params) != 2:
        return await message.channel.send("Слоняра ебаная напиши кого уебать")
    member : discord.Member = message.guild.get_member_named(params[1])
    if member:
        await member.edit(timed_out_until=discord.utils.utcnow() + datetime.timedelta(minutes=1), reason="за тупость")
        return await message.channel.send(f"{params[1]} теперь мабута")
    else:
        return await message.channel.send("Да нет такого салаги слоняра ты ебаная")
    

async def joined(message : discord.Message):
    params = message.content.split(' ')
    
    if(len(params) != 2):
        return await message.channel.send(f'Напиши нормально команду мабута')
    if(params[1] == "me"):
        return await message.channel.send(f"Ты на сервере с {message.author.joined_at.strftime('%d.%m.%Y %H:%M:%S')}")
    member : discord.Member = message.guild.get_member_named(params[1])
    if member:
        return await message.channel.send(f"{params[1]} на сервере с {member.joined_at.strftime('%d.%m.%Y %H:%M:%S')}")
    else:
        return await message.channel.send("Да нет такого салаги слоняра ты ебаная")

def AddNiggaCount(s):
    BDManager.AddNiggaCount(s)