
import discord
from discord.ext import commands
import os

# =====================================
# NVX SYSTEM | CONFIGURATION
# =====================================

TOKEN = os.getenv("DISCORD_TOKEN")

intents = discord.Intents.default()
intents.members = True
intents.message_content = True

bot = commands.Bot(
    command_prefix="!",
    intents=intents,
    help_command=None
)

# =====================================
# BOT START
# =====================================

@bot.event
async def on_ready():
    await bot.tree.sync()

    print("=" * 40)
    print("       NVX SYSTEM")
    print("=" * 40)
    print(f"Bot Name: {bot.user}")
    print(f"Bot ID: {bot.user.id}")
    print(f"Servers: {len(bot.guilds)}")
    print("Status: ONLINE")
    print("=" * 40)

# =====================================
# PING COMMAND
# =====================================

@bot.tree.command(
    name="ping",
    description="Check NVX SYSTEM latency"
)
async def ping(interaction: discord.Interaction):

    latency = round(bot.latency * 1000)

    embed = discord.Embed(
        title="🏓 NVX SYSTEM",
        description=f"System Latency: `{latency}ms`",
        color=discord.Color.blurple()
    )

    await interaction.response.send_message(embed=embed)

# =====================================
# BOT INFO
# =====================================

@bot.tree.command(
    name="botinfo",
    description="Show NVX SYSTEM information"
)
async def botinfo(interaction: discord.Interaction):

    embed = discord.Embed(
        title="⚡ NVX SYSTEM",
        description="Advanced Discord Management System.",
        color=discord.Color.blurple()
    )

    embed.add_field(
        name="🤖 Bot",
        value=str(bot.user),
        inline=True
    )

    embed.add_field(
        name="🌐 Servers",
        value=str(len(bot.guilds)),
        inline=True
    )

    embed.add_field(
        name="📡 Latency",
        value=f"{round(bot.latency * 1000)}ms",
        inline=True
    )

    embed.set_footer(
        text="NVX SYSTEM | Management & Security"
    )

    await interaction.response.send_message(embed=embed)

# =====================================
# ERROR HANDLING
# =====================================

@bot.event
async def on_command_error(ctx, error):
    print(f"Error: {error}")

# =====================================
# TOKEN CHECK
# =====================================

if not TOKEN:
    raise RuntimeError("DISCORD_TOKEN is missing!")

# =====================================
# RUN SYSTEM
# =====================================

bot.run(TOKEN)
