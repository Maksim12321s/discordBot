from MusicBot.bot import MusicBot
import settings as s
import discord
from discord.ext import commands
from MusicBot.api import *
from MusicManager.musicManager import MusicManager
from AudioInstaller.AudioInstaller import AudioManager

intents = discord.Intents.default()
intents.message_content = True
intents.members = True
intents.voice_states = True


manager = AudioManager(s.ydl_opts)
mm = MusicManager(manager=manager) 

bot = MusicBot(intents=intents, command_prefix=s.COMMAND_PREFIX)
bot.AddCommand(name="!hello",func=Hello)
bot.AddCommand(name="!niggacount",func=NiggaCount)
bot.AddCommand(name="!voice", func=Voice,chatList=["bot"])
bot.AddCommand(name="!play", func=mm.Play,chatList=["bot"])
bot.AddCommand(name="!stop", func=mm.Stop,chatList=["bot"])
bot.AddCommand(name="!resume", func=mm.Resume,chatList=["bot"])
bot.AddCommand(name="!disconnect", func=Disconnect, chatList=["bot"])
bot.AddCommand(name="!skip", func=mm.Skip, chatList=["bot"])
bot.AddCommand(name="!Vportal", func=ValheimPortals, chatList=["bot"])
bot.AddCommand(name="!kill", func=SecretCommand, chatList=["secret"],userList=["deadaf","lolalilu8287"],sec=True)
bot.AddCommand(name="!joined", func=joined)
# bot.AddCommand(name="!trackInfo", func=TrackInfo, chatList=["bot"])


bot.run('')



