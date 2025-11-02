import discord
from discord.ext import commands
import os
import asyncio
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()
DISCORD_TOKEN = os.getenv('DISCORD_TOKEN')

# Check if the 'cogs' directory exists, and create it if it doesn't
cogs_dir = './cogs'
if not os.path.exists(cogs_dir):
    os.makedirs(cogs_dir)

# Bot intents
intents = discord.Intents.default()
intents.message_content = True  # Required for reading message content
intents.members = True # Required for accessing members

# Initialize the bot
bot = commands.Bot(command_prefix='!', intents=intents)

@bot.event
async def on_ready():
    print(f'Logged in as {bot.user.name} ({bot.user.id})')
    print('------')
    # Load all cogs in the 'cogs' directory
    for filename in os.listdir(cogs_dir):
        if filename.endswith('.py'):
            try:
                await bot.load_extension(f'cogs.{filename[:-3]}')
                print(f'Loaded cog: {filename[:-3]}')
            except Exception as e:
                print(f'Failed to load cog {filename[:-3]}.')
                print(f'Error: {e}')


async def main():
    async with bot:
        await bot.start(DISCORD_TOKEN)

if __name__ == "__main__":
    asyncio.run(main())