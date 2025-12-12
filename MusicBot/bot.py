import discord
import AudioInstaller.AudioInstaller
import settings as s
import datetime
from AudioInstaller import AudioInstaller
from MusicBot.command import Command
from MusicBot.api import *

class MusicBot(discord.Client):
    def __init__(self,command_prefix, intents:discord.Intents):
        super().__init__(command_prefix=command_prefix,intents=intents)
        self.commans = dict()
        self.__CustomCommands : dict[str:Command] = dict()

    async def on_message(self, message: discord.Message):
        if message.author == self.user:
            return 
        
        for i in s.BAN_LIST:
            if(message.content.lower().__contains__(i)):
                await message.author.timeout(datetime.timedelta(hours=1),reason="за тупость")
                await message.delete()
                await message.channel.send(f'{message.author} отлетел за тупость cообщение: {message.content}')
                return
        if(message.content.__contains__("nigga")):
            AddNiggaCount(message.content.count("nigga"))
        # if message.author.name == "pivnaya_siska":
        #     return await message.channel.send("Ты сын шлюхи") 

        #commands handler
        if message.content.startswith(s.COMMAND_PREFIX):
            commandName = message.content.split(" ")[0]
            try:
                if self.__CustomCommands.get(commandName) == None:
                    raise Exception("Not valid command")
                command : Command = self.__CustomCommands[commandName]
                if command.IsValid(message.channel.name, message.author.name, message.author.roles):
                    func = command.getFunc()
                    await func(message)
                elif not command.IsChatValid(message.channel.name):
                    if command.IsCommandSecret():
                        raise Exception("Incorrect chat")
                    return await message.channel.send(f'{message.author.nick} иди в пиши в другой канал, даун')
                elif not command.IsRoleValid(message.author.roles) or not command.IsUserValid(message.author.name):
                    if command.IsCommandSecret():
                        raise Exception("Incorrect role or user")
                    return await message.channel.send(f'{message.author.nick} у тебя нет прав на эту команду, даун')
            except discord.ClientException as e:
                print(f'Error {e} ')
                await message.channel.send("Че то не могу подключиться, слоняра ты ебаная")
            except Exception as e:
                print(f'Error: {e}')
                await message.channel.send("Хуйня а не комманда")
                return
        
    def AddCommand(self,name,func, chatList = [Command.ALL],userList = [Command.ALL], rolesList = [Command.ALL], sec = False):
        try:
            if self.__CustomCommands.get(name) != None:
                raise Exception("Command with this name is already exists")
            else:
                self.__CustomCommands[name] = Command(name=name,accessList=chatList,func=func,userList=userList,rolesList=rolesList,sec=sec)
        except Exception as e:
            print(f'Error: {e}')
        return
    