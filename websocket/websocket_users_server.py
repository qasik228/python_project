import asyncio

import websockets
from websockets import ServerConnection


async def echo(websocket: ServerConnection):
    async for message in websocket:
        print(f"A message has been received from a user: {message}")
        #response = f"Сервер получил {message}"
        #await websocket.send(response)

        for i in range(1, 6):
            response = f"{i} User message: {message}"
            print(response)
            await websocket.send(response)


async def main():
    server = await websockets.serve(echo, "localhost", 8765)
    print("Websocket server is running - ://localhost:8765")
    await server.wait_closed()


asyncio.run(main())