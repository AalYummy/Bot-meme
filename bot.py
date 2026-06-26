import discord
import random
import os
import requests
from discord.ext import commands

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='$', intents=intents)

@bot.event
async def on_ready():
    print(f'We have logged in as {bot.user}')

@bot.command()
async def hello(ctx):
    await ctx.send(f'Hi! I am a bot {bot.user}!')

@bot.command()
async def heh(ctx, count_heh = 5):
    await ctx.send("he" * count_heh)

@bot.command()
async def roll(ctx, dice: str):
    """Mengacak dadu dengan format NdN (Contoh: $roll 2d6)"""
    try:
        rolls, limit = map(int, dice.split('d'))
    except Exception:
        await ctx.send('Formatnya harus NdN! Contoh: $roll 2d6')
        return

    result = ', '.join(str(random.randint(1, limit)) for r in range(rolls))
    await ctx.send(result)

@bot.command()
async def mem(ctx):
    daftar_file = os.listdir('images')
    img_name = random.choice(daftar_file)
    with open(f'images/{img_name}', 'rb') as f:
        picture = discord.File(f)
        
    await ctx.send(file=picture)


def get_duck_image_url():    
    url = 'https://random-d.uk/api/random'
    res = requests.get(url)
    data = res.json()
    return data['url']


@bot.command('duck')
async def duck(ctx):
    '''Setelah kita memanggil perintah bebek (duck), program akan memanggil fungsi get_duck_image_url'''
    image_url = get_duck_image_url()
    await ctx.send(image_url)


def get_dog_image_url():    
    url = 'https://random.dog/woof.json'
    res = requests.get(url)
    data = res.json()
    return data['url']  # Mengambil link gambar dari file JSON

@bot.command('dog')
async def dog(ctx):
    '''Setelah memanggil perintah $dog, bot akan mengirimkan gambar anjing acak'''
    try:
        image_url = get_dog_image_url()
        await ctx.send(image_url)
    except Exception as e:
        await ctx.send("Gagal mengambil gambar anjing :(")
        print(e)

bot.run("TOKEN")