import discord
from discord.ext import commands
import logging
from dotenv import load_dotenv
# import os

#? This is a sample code for discord bot with openai integration
# # from openai import OpenAI
# from huggingface_hub import InferenceClient








secret_role = "Pankaj"

# intents = discord.Intents.default()
# intents.message_content = True

# client = discord.Client(intents=intents)

# @client.event
# async def on_ready():
#     print(f"✅ Logged in as {client.user}")

# @client.event
# async def on_message(message):
#     # Ignore bot's own messages
#     if message.author == client.user:
#         return

#     # If bot is mentioned
#     if client.user in message.mentions:
#         channel = message.channel
#         try:
#             user_input = message.content.replace(f"<@{client.user.id}>", "").strip()

#               # ✅ Correct Hugging Face API call
#             response = hf_client.text_generation(
#                 model="meta-llama/Llama-2-7b-chat-hf",  # you can change model
#                 prompt=f"User: {user_input}\nBot:",
#                 max_new_tokens=200,
#                 temperature=0.7,
#             )
#             messageToSend = response.output_text
#             await channel.send(messageToSend)
#         except Exception as e:
#             await channel.send(f"⚠️ Error: {str(e)}")


# client.run(token)

#! basic login for our project

handler = logging.FileHandler(filename='discord.log',encoding='utf-8', mode='w')

#! intents needs for the discord
intents = discord.Intents.default()
intents.message_content = True
intents.members = True

#! To create a bot 
bot = commands.Bot( command_prefix = '!', intents=intents)

#! Handling bot
@bot.event
async def on_ready(): # to handle when bot is ready
    print(f"we are ready to go in {bot.user.name}")

@bot.event
async def on_member_join(member): # to handle new members
    await member.send(f"Welcome to the server {member.name}!")

@bot.event
async def on_message(message): # to handle messages
    if message.author == bot.user:
        return
    
    if "shit" in message.content.lower(): # to avoid case sensitivity
        await message.delete()
        await message.channel.send(f"{message.author.mention} Please avoid using such language here!")

#! This is used continue other commands
    await bot.process_commands(message)

@bot.command()
async def Hello(ctx): # ctx = context 
    await ctx.send(f"Hello, how may i help you {ctx.author.mention}!")
#! To add a new role 
@bot.command()
async def assign(ctx):
    role = discord.utils.get(ctx.guild.roles, name=secret_role)
    if role:
        await ctx.author.add_roles(role)
        await ctx.send(f"{ctx.author.mention} you have been given the role {role.name}")
    else:
        await ctx.send("role not found")

#! To remove that role

@bot.command()
async def remove(ctx):
    role = discord.utils.get(ctx.guild.roles, name=secret_role)
    if role:
        await ctx.author.remove_roles(role)
        await ctx.send(f"{ctx.author.mention} your role {role.name} has been remove")
    else:
        await ctx.send("role not found")


@bot.command()
async def dm(ctx, *,msg):
    await ctx.author.send(f"You said {msg}")

@bot.command()
async def reply(ctx):
    await ctx.reply("This is your msg")

@bot.command()
async def poll(ctx, *, question):
    embed = discord.Embed(title="New poll",description= "Question")
    poll_message = await ctx.send(embed=embed)
    await poll_message.add_reaction("😂")
    await poll_message.add_reaction("😒")


@bot.command()
@commands.has_role(secret_role)
async def secret(ctx):
    await ctx.send("welcome to the club!")

@secret.error
async def secret_error(ctx,error):
    if isinstance(error, commands.MissingRole):
        await ctx.send("You don't have to permission to do that !")



#! To Run bot
bot.run(token, log_handler=handler, log_level=logging.DEBUG)





#? This is a sample code for discord bot with openai integration


# requirements:
#   pip install -U discord.py python-dotenv huggingface_hub

# import os
# import re
# import discord
# from dotenv import load_dotenv
# from huggingface_hub import InferenceClient

# load_dotenv()
# DISCORD_TOKEN = os.getenv("DISCORD_TOKEN")
# HF_TOKEN = os.getenv("HF_TOKEN")  # create at https://huggingface.co/settings/tokens

# # Pick an open (ungated) chat model to avoid 403s.
# MODEL_ID = "HuggingFaceH4/zephyr-7b-beta"   # or "mistralai/Mistral-7B-Instruct-v0.2"

# intents = discord.Intents.default()
# intents.message_content = True
# client = discord.Client(intents=intents)

# # Create the HF client once (pass model + token; token boosts rate limits)
# hf = InferenceClient(model=MODEL_ID, token=HF_TOKEN, timeout=60)

# def strip_bot_mention(text: str, bot_id: int) -> str:
#     # Handles both <@id> and <@!id> mention formats
#     return re.sub(rf"<@!?{bot_id}>", "", text).strip()

# @client.event
# async def on_ready():
#     print(f"Logged in as {client.user} (id: {client.user.id})")

# @client.event
# async def on_message(message: discord.Message):
#     if message.author.bot:
#         return

#     # reply when the bot is mentioned
#     if client.user in message.mentions:
#         user_prompt = strip_bot_mention(message.content, client.user.id) or "Say hello briefly."
#         try:
#             # Hugging Face expects `prompt=`, not `inputs=`
#             text = hf.text_generation(
#                 prompt=f"### Instruction:\n{user_prompt}\n\n### Response:\n",
#                 max_new_tokens=200,
#                 temperature=0.7,
#                 repetition_penalty=1.1,
#                 stop=["### Instruction:"],  # optional stop sequence
#             )
#             await message.channel.send(text.strip())
#         except Exception as e:
#             # Surface the real error so we know what's wrong
#             await message.channel.send(f"⚠️ HF error: {type(e).__name__}: {e}")

# if __name__ == "__main__":
#     if not DISCORD_TOKEN:
#         raise RuntimeError("Set DISCORD_TOKEN in your .env")
#     client.run(DISCORD_TOKEN)
