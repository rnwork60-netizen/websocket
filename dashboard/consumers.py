from channels.generic.websocket import AsyncWebsocketConsumer
import json
import asyncio
import random

class DashboardConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        await self.accept()
        # Start the sending loop
        asyncio.create_task(self.send_data())

    async def send_data(self):
        while True:
            await self.send(text_data=json.dumps({
                "active_users": random.randint(5, 100),
                "live_orders": random.randint(1, 20)
            }))
            await asyncio.sleep(2)
