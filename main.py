import discord
from discord.ext import commands
from PIL import Image
import os
import uuid
import asyncio
from dotenv import load_dotenv

load_dotenv()  # load .env file
TOKEN = os.getenv("DISCORD_BOT_TOKEN")

intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix="jadiin ", intents=intents)


@bot.event
async def on_ready():
    print(f'✅ Logged in as {bot.user}')


@bot.command()
async def gif(ctx):
    if not ctx.message.attachments:
        return await ctx.send("⚠️ Please attach an image!")

    attachment = ctx.message.attachments[0]

    # Generate unique filenames
    unique_id = uuid.uuid4().hex
    img_path = f"input_{unique_id}.png"
    gif_path = f"output_{unique_id}.gif"

    await attachment.save(img_path)

    # Run blocking image processing in a thread
    def make_gif():
        img = Image.open(img_path).convert("RGB")  # ensure correct format
        img.save(gif_path, format="GIF")

    await asyncio.to_thread(make_gif)

    # Send back the GIF
    await ctx.send(file=discord.File(gif_path))

    # Clean up temp files
    os.remove(img_path)
    os.remove(gif_path)


bot.run(TOKEN)
