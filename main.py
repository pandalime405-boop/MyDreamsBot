import discord
from discord.ext import commands
from keep_alive import keep_alive

TOKEN = "ТВОЙ_DISCORD_BOT_TOKEN"  # краще через змінні середовища

intents = discord.Intents.default()
bot = commands.Bot(command_prefix="/", intents=intents)

@bot.event
async def on_ready():
    print(f"🚀 {bot.user} ONLINE")

@bot.command()
async def dream(ctx):
    await ctx.send("Тут буде твоє повідомлення / банер Tesla Semi")

keep_alive()  # запускає вебсервер Flask
bot.run(TOKEN)
