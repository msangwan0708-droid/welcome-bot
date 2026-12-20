import os, discord
from discord.ext import commands
intents=discord.Intents.default(); intents.members=True
bot=commands.Bot(command_prefix="!", intents=intents)
@bot.event
async def on_member_join(member):
    ch=discord.utils.get(member.guild.text_channels, name="welcome")
    if ch: await ch.send(f"👋 Welcome {member.mention}!")
    role=discord.utils.get(member.guild.roles, name="Member")
    if role: await member.add_roles(role)
bot.run(os.getenv("DISCORD_TOKEN"))
