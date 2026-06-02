# This example requires the 'message_content' intent.
from dotenv import load_dotenv
import os
import discord
from discord.ext import commands
from discord import app_commands

load_dotenv()

intents = discord.Intents.default()
intents.message_content = True


class Client(commands.Bot):

    async def on_ready(self):
        print(f'We have logged in as {self.user}')

        try:
            guild = discord.Object(id=int(os.getenv('SERVER_ID')))
            synced = await self.tree.sync(guild=guild)
            print(f'Synced {len(synced)} command(s) to the server({guild}).')
        except Exception as e:
            print(f'Failed to sync commands: {e}')

client = Client(command_prefix='!', intents=intents)
guild_id = discord.Object(id=int(os.getenv('SERVER_ID')))

#commands
@client.tree.command(name="ping", description="Replies with Pong!", guild=guild_id)
async def ping(interaction: discord.Interaction):
    await interaction.response.send_message("Pong!")

client.run(os.getenv('BOT_TOKEN'))
