import os
import discord
from discord.ext import commands
from dotenv import load_dotenv
import requests

load_dotenv()
TOKEN = os.getenv("DISCORD_TOKEN")
# Intents: para comandos con prefijo que leen mensajes
intents = discord.Intents.default()
intents.message_content = True

# Esto crea la instancia del bot .Prefijo "!" 
bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"Conectado como {bot.user} (ID: {bot.user.id})")

# comando para agregar al canal de voz al bot
@bot.command()
async def join(ctx):
    if ctx.author.voice:  # Verifica que el usuario esté en un canal
        channel = ctx.author.voice.channel
        await channel.connect()
        await ctx.send("Me uní al canal de voz")
    else:
        await ctx.send("Primero únete a un canal de voz")

# comando para sacar del canal de voz al bot
@bot.command()
async def leave(ctx):
    if ctx.voice_client:  # Verifica que el bot esté en un canal
        await ctx.voice_client.disconnect()
        await ctx.send("Me desconecté del canal de voz")
    else:
        await ctx.send("No estoy en un canal de voz")

# comando para repetir lo que dice el usuario
@bot.command(name="say")
async def say(ctx: commands.Context, *, text: str):
    await ctx.send(f'{ctx.author} dijo: {text}')

# comando para mostrar la info del usuario
@bot.command(name="userinfo")
async def userinfo(ctx, member: discord.Member = None):
    member = member or ctx.author
    embed = discord.Embed(title=str(member), color=discord.Color.green())
    embed.add_field(name="ID", value=member.id)
    embed.add_field(name="Joined", value=member.joined_at)
    embed.set_thumbnail(url=member.display_avatar.url)
    await ctx.send(embed=embed)

# comando para ver el avatar del usuario en el chat
@bot.command(name="avatar")
async def avatar(ctx, member: discord.Member = None):
    member = member or ctx.author
    await ctx.send(member.display_avatar.url)

@bot.command(name="consejo")
async def mostrar_consejo(ctx):
    response = requests.get("https://api.adviceslip.com/advice")
    consejo = response.json()
    await ctx.send("consejo: " + consejo["slip"]["advice"])


bot.run(TOKEN)
