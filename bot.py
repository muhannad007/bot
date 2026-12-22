import os
import asyncio
from aiohttp import web
from dotenv import load_dotenv
from telethon import TelegramClient, events
from telethon.sessions import StringSession

load_dotenv()

API_ID = int(os.getenv("API_ID"))
API_HASH = os.getenv("API_HASH")
SESSION_STRING = os.getenv("SESSION_STRING")
DESTINATION_CHANNEL = os.getenv("DESTINATION_CHANNEL")

KEYWORDS = ['iot', 'embedded', 'robotics', 'frontend', 'web developer' , 'مطور', 'برمجيات', 'full stack', 'software', 'front end', 'front-end', 'back end', 'back-end', 'full-stack', 'software developer', 'backend', 'node.js', 'react', 'typescript', 'javascipt']
SOURCE_CHATS = ['@arabonlinework', '@tawasolsyria', '@jobs963', '@ZAD_Jobs', '@recruitment_vacancies', '@Step_Up_Agency', '@SooqSyriaOfficial', '@sgTechCareers', '@jodfreelancer', '@manaradvertising26', '@teleworksjobs', '@jobAndTrainingInSyria', '@programmer', '@decentrajobs', '@remotejobss', '@wazifnico', '@syrjob',]

client = TelegramClient(StringSession(SESSION_STRING), API_ID, API_HASH)

@client.on(events.NewMessage(chats=SOURCE_CHATS if SOURCE_CHATS else None))
async def handle_new_message(event):
    if not event.text:
        return
    message_text = event.text.lower()
    if any(keyword.lower() in message_text for keyword in KEYWORDS):
        print(f"Match found! Forwarding from {event.chat_id}...")
        await client.forward_messages(DESTINATION_CHANNEL, event.message)

# Minimal web server to satisfy Render's Web Service port check
async def health_check(request):
    return web.Response(text="Bot is alive!")

async def main():
    app = web.Application()
    app.router.add_get("/", health_check)
    runner = web.AppRunner(app)
    await runner.setup()
    port = int(os.getenv("PORT", 8080))
    site = web.TCPSite(runner, "0.0.0.0", port)
    await site.start()
    print(f"Health server running on port {port}")

    await client.start()
    print("Telethon client started!")
    await client.run_until_disconnected()

if __name__ == "__main__":
    asyncio.run(main())
