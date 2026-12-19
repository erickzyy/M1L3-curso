import random
import discord

# A variável intents armazena as permissões do bot
intents = discord.Intents.default()
# Ativar a permissão para ler o conteúdo das mensagens
intents.message_content = True
# Criar um bot e passar as permissões
client = discord.Client(intents=intents)


def gen_pass(pass_length):
  elements = "+-/*!&$#?=@<>"
  password = ""
  for i in range(pass_length):
    password += random.choice(elements)
  return password


def flip_coin():
  return random.choice(["Cara", "Coroa"])


@client.event
async def on_ready():
  print(f"Fizemos login como {client.user}")


@client.event
async def on_message(message):
  if message.author == client.user:
    return
  if message.content.startswith("$hello"):
    await message.channel.send("Hello!")
  elif message.content.startswith("$bye"):
    await message.channel.send("\U0001f642")
  elif message.content.startswith("$coin"):
    await message.channel.send(f"Deu **{flip_coin()}**!")
  elif message.content.startswith("$password"):
    try:
      raw_length = message.content.split("$password", 1)[1].strip()
      length = int(raw_length) if raw_length else 12
      if length <= 0:
        await message.channel.send("Usa um número maior que 0.")
        return
      await message.channel.send(gen_pass(length))
    except ValueError:
      await message.channel.send("Manda um número válido, ex: `$password 12`.")
  else:
    await message.channel.send(message.content)
