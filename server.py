
import asyncio
import websockets
import numpy as np
import struct
import random

PORT = 8080
WIDTH = 512

async def stream(websocket):
    print("Client connected")
    while True:
        # Simulated RF spectrum data
        data = np.random.rand(WIDTH).astype("float32") * 0.6

        # Add occasional spike signals
        if random.random() > 0.8:
            idx = random.randint(0, WIDTH-1)
            data[idx:idx+3] = 0.9

        await websocket.send(data.tobytes())
        await asyncio.sleep(0.05)

async def handler(websocket):
    await stream(websocket)

async def main():
    async with websockets.serve(handler, "0.0.0.0", PORT):
        print(f"WebSocket server running on ws://localhost:{PORT}")
        await asyncio.Future()

if __name__ == "__main__":
    asyncio.run(main())
