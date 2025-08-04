from telethon import TelegramClient, events
import os
import asyncio

#API_ID = 
#API_HASH = ''
#CHANNEL = ''

#KEYWORDS_KAB = ['']
#KEYWORDS_AIR = ['']

can_play_signal = True

def contains_any_keyword(text, keywords):
    text = text.lower()
    return any(word.lower() in text for word in keywords)

def play_kab_signal():
    cmd = '''
    ffmpeg -f lavfi -i "
    sine=f=1000:d=0.2[s1];
    sine=f=1000:d=0.2[s2];
    sine=f=1000:d=0.2[s3];
    sine=f=1000:d=0.2[s4];
    sine=f=1000:d=0.2[s5];
    sine=f=1000:d=0.2[s6];
    sine=f=1000:d=0.2[s7];
    sine=f=1000:d=0.2[s8];
    sine=f=1000:d=0.2[s9];
    sine=f=1000:d=0.2[s10];
    [s2]adelay=500|500[s2d];
    [s3]adelay=1000|1000[s3d];
    [s4]adelay=1500|1500[s4d];
    [s5]adelay=2000|2000[s5d];
    [s6]adelay=2500|2500[s6d];
    [s7]adelay=3000|3000[s7d];
    [s8]adelay=3500|3500[s8d];
    [s9]adelay=4000|4000[s9d];
    [s10]adelay=4500|4500[s10d];
    [s1][s2d][s3d][s4d][s5d][s6d][s7d][s8d][s9d][s10d]amix=inputs=10,volume=2
    " -t 10 -f alsa "default"
    '''
    os.system(cmd)

def play_air_signal():
    cmd = '''
    ffmpeg -f lavfi -i "
    sine=f=1000:d=0.2[s1];
    sine=f=1000:d=0.2[s2];
    sine=f=1000:d=0.2[s3];
    [s2]adelay=500|500[s2d];
    [s3]adelay=1000|1000[s3d];
    [s1][s2d][s3d]amix=inputs=3,volume=1
    " -t 1.5 -f alsa "default"
    '''
    os.system(cmd)

client = TelegramClient('', API_ID, API_HASH)

async def cooldown():
    global can_play_signal
    await asyncio.sleep(20)
    can_play_signal = True
    #print("")

@client.on(events.NewMessage(chats=CHANNEL))
async def handler(event):
    global can_play_signal
    message = event.message.message

    if not can_play_signal:
        return

    if contains_any_keyword(message, KEYWORDS_KAB):
        #print(f"")
        play_kab_signal()
        can_play_signal = False
        asyncio.create_task(cooldown())

    elif contains_any_keyword(message, KEYWORDS_AIR):
        #print(f"")
        play_air_signal()
        can_play_signal = False
        asyncio.create_task(cooldown())

#print("")
client.start()
client.run_until_disconnected()
