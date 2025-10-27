#https://discord.com/api/oauth2/authorize?client_id=983413249238270002&permissions=283467958272&scope=bot

import discord
import os
import random
from dotenv import load_dotenv
from discord.ext import commands
from keep_alive import keep_alive
from datetime import date, timedelta, datetime
import datetime
import numpy as np
import bisect


load_dotenv()
help_command = commands.DefaultHelpCommand(
    no_category = 'Commands'
)

DISCORD_TOKEN = os.getenv("token5")
bot = commands.Bot(command_prefix="^", case_insensitive=True,  help_command = help_command)


@bot.command
async def ping(ctx):
	await ctx.channel.send("pong")



###################################################

@bot.command(
  help = "Specify a channel by putting the channel name after the command \n Putting nothing for channel_name gets the oldest message in this channel",
	brief="Sends the oldest messagee from the channel"
)
async def old(ctx, channel_name= None):
  if (channel_name == None):
    channel = ctx.channel
  else:
    channel = discord.utils.get(ctx.guild.channels, name=channel_name)
  
  today = date.today()
  oldest = await channel.history(limit = 20, oldest_first = True).flatten()

  for x in oldest:
    if (x.content != '' and not(x.content.startswith("$"))) :
      embedOld = discord.Embed(description= x.content + "\n[Message](" + x.jump_url + ")", color=0x004BFF)
      embedOld.set_author(name= x.author.display_name, url= x.jump_url, icon_url=x.author.avatar_url)
      embedOld.timestamp = x.created_at
      embedOld.set_footer(text = x.channel.name)
      await ctx.send(embed=embedOld)
      break
    elif (x.content == ''and not(x.content.startswith("$"))) : 
      try :
        embedOld = discord.Embed(description= "\n[Message](" + x.jump_url + ")", color=0x004BFF)
        embedOld.set_author(name= x.author.display_name, url= x.jump_url, icon_url=x.author.avatar_url)
        embedOld.set_image(url= x.attachments[0].url)
        embedOld.timestamp = x.created_at
       
        await ctx.send(embed=embedOld)
        break
      except:
        pass

###################################################

@bot.command(
  help = "Specify a channel by putting the channel name after the command \n Putting nothing for channel_name selects a random message or image in this channel \n Putting 'all' selects a random message or image from a random channel ",
	brief="Selects a random message or image from the channel"
)

async def rand(ctx, channel_name= None):
  guild1 = ctx.message.guild

  if (channel_name == None ) :
    channel = ctx.channel
  elif (channel_name == "all"):
    channel = random.choice(guild1.text_channels)
  else:
      channel = discord.utils.get(ctx.guild.channels, name=channel_name)

  
  todayDate = date.today()

  try:
      oldestList = await channel.history(limit = 20, oldest_first = True).flatten()
  except:
    if channel_name == "all":
      channel = random.choice(guild1.text_channels)
    else:
      await ctx.send ("Sorry! I don't have access to " + channel.name)
      
  oldestDate = (oldestList[0].created_at).date()

  timeBetween = todayDate - oldestDate
  daysBetween = timeBetween.days
  randomNum = random.randrange(daysBetween)
  randomDate = oldestDate + datetime.timedelta(days = randomNum)
  randomDateTime = datetime.datetime.combine(randomDate, datetime.datetime.min.time())


  randList = (await channel.history(limit = 20, around = 
  randomDateTime).flatten())
  random.shuffle(randList)

  for x in randList:
    if (len(x.attachments) <= 0 and not(x.content.startswith("$"))) :
      embedMes = discord.Embed(description= x.content + "\n[Message](" + x.jump_url + ")", color=0xFF0000)
      embedMes.set_author(name= x.author.display_name, url= x.jump_url, icon_url=x.author.avatar_url)
      embedMes.timestamp = x.created_at
      embedMes.set_footer(text = x.channel.name)
      
      await ctx.send(embed=embedMes)
      break
    elif (len(x.attachments) > 0 and not(x.content.startswith("$"))) : 
      try :
        embedMes = discord.Embed(description= "\n[Message](" + x.jump_url + ")", color=0x00ff00)
        embedMes.set_author(name= x.author.display_name, url= x.jump_url, icon_url=x.author.avatar_url)
        embedMes.set_image(url= random.choice(x.attachments).url)
        embedMes.timestamp = x.created_at
        embedMes.set_footer(text = x.channel.name)
       
        await ctx.send(embed=embedMes)
        break
      except:
        pass


###################################################
    
@bot.command(
  help = "Specify a channel by putting the channel name after the command \n Putting nothing for channel_name selects a  random image in this channel \n Putting 'all' selects a random image from a random channel ",
	brief="Selects a random image from the channel"
)

async def randimage(ctx, channel_name= None):
  finishAll = False;
  finishRand = False;

  while (finishAll != True):
    
    guild1 = ctx.message.guild

    if (channel_name == None ) :
      channel = ctx.channel
    elif (channel_name == "all"):
      channel = random.choice(guild1.text_channels)
    else:
      channel = discord.utils.get(ctx.guild.channels, name=channel_name)

    todayDate = date.today()

    try:
      oldestList = await channel.history(limit = 20, oldest_first = True).flatten()
    except:
      if channel_name == "all":
        channel = random.choice(guild1.text_channels)
      else:
        await ctx.send ("Sorry! I don't have access to " + channel.name)
        
    oldestDate = (oldestList[0].created_at).date()
  
    timeBetween = todayDate - oldestDate
    numOfMessages = timeBetween.days

    if (numOfMessages < 499):
      randDayList = list(range(0, numOfMessages + 1))

    numTrys = 0
    while (finishRand != True):
      numTrys += 1
      passActive = False;

      if numTrys > 15:
        if channel_name == "all":
          channel = random.choice(guild1.text_channels)
        else:
          await ctx.send("Sorry! Cannot find image in " + channel.name)
          passActive = True;
          break
      if (numOfMessages < 400):
        randomNum = random.choice(randDayList)
      else:
        randomNum = random.randrange(numOfMessages)
         
      if passActive == True:
        break
        
      randomDate = oldestDate + datetime.timedelta(days = randomNum)
      randomDateTime = datetime.datetime.combine(randomDate, datetime.datetime.min.time())
      oldDateTime = datetime.datetime.combine(oldestDate, datetime.datetime.min.time())
    
     
      randList = (await channel.history(limit = 20, around = 
      randomDateTime).flatten())
  
      
      for x in list(randList):
        delta = (abs(x.created_at - randomDateTime))
        
        if (delta.days > 10 or len(x.attachments) <= 0):
          creation = x.created_at - oldDateTime
          randList.remove(x)

          if (numOfMessages < 400):
            randDayList[:] = [i for i in randDayList if not randomNum < i < creation.days] 
          
      if (len(randList) > 0):
        finishRand = True

    if passActive == True:
        break
      
    if passActive == False:
      random.shuffle(randList)
      for x in randList:
        try :
          embedMes = discord.Embed(description= "\n[Message](" + x.jump_url + ")", color=0xFF5A00)
          embedMes.set_author(name= x.author.display_name, url= x.jump_url, icon_url=x.author.avatar_url)
          embedMes.set_image(url= random.choice(x.attachments).url)
          embedMes.timestamp = x.created_at
          embedMes.set_footer(text = x.channel.name)
          await ctx.send(embed=embedMes)
  
          finishAll = True;
          break
        except:
            pass
    
keep_alive()
bot.run(DISCORD_TOKEN)

  


