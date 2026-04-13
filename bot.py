import discord
from discord.ext import commands, tasks
import os, random
import requests
import datetime
import pytz

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='$', intents=intents)


tz = pytz.timezone('Europe/Warsaw')

test_channel = None

@bot.command()
async def start(ctx):
    global test_channel
    test_channel = ctx.channel
    aloes.start()
    kaktus.start()
    co_tydzien.start()
    await ctx.send("Start debug 🚀")

@tasks.loop(seconds=604800) # co 7 dni
async def aloes():
    if test_channel:
        await test_channel.send("Podlej ALOES !!!!")
        
@tasks.loop(seconds=604800*2) # co 14 dni
async def kaktus():
    if test_channel:
        await test_channel.send("Podlej KAKTUS !!!!")
        
@tasks.loop(time=datetime.time(hour=19, minute=21, tzinfo=tz)) # co 14 dni
async def co_tydzien():
    if test_channel:
        await test_channel.send("Co tydzien")
        

                               
@bot.event
async def on_ready():
    print(f'Zalogowałeś się jako {bot.user}')


def get_duck_image_url():
    url = 'https://random-d.uk/api/random'
    res = requests.get(url)
    data = res.json()
    return data['url']

@bot.command('duck')
async def duck(ctx):
    '''Za każdym razem, gdy wywoływane jest żądanie kaczki, program wywołuje funkcję get_duck_image_url'''
    image_url = get_duck_image_url()
    await ctx.send(image_url)

@bot.command()
async def mem(ctx):
    img_name = random.choice(os.listdir('memes'))
    with open(f'memes/{img_name}', 'rb') as f:
        picture = discord.File(f)
 
    await ctx.send(file=picture)


@bot.command()
async def get_channel_id(ctx):
    channel_id = ctx.channel.id
    await ctx.send(f'ID tego kanału to: {channel_id}')


bot.run(TOKEN)
