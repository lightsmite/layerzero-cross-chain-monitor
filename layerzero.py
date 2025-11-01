import asyncio
import aiohttp

class layerzero_cross_chain_monitor:
    def __init__(self):
        self.running = False
    
    async def start(self):
        self.running = True
        while self.running:
            await asyncio.sleep(1)
