import discord
from discord.ext import commands
from PIL import Image
import os
import uuid
import asyncio
from flask import Flask

app = Flask(__name__)
intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix="jadiin ", intents=intents)

@app.route('/')
def home():
    return 'Bot is running!'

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
    try:
        os.remove(img_path)
        os.remove(gif_path)
    except FileNotFoundError:
        pass  # Handle case where files are already deleted

async def start_bot():
    await bot.start(os.getenv("DISCORD_BOT_TOKEN"))

if __name__ == '__main__':
    loop = asyncio.get_event_loop()
    loop.create_task(start_bot())
    app.run(host='0.0.0.0', port=8080)