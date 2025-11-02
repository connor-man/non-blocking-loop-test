from pyscript import display, window

last_time = ""
tick = 0
def now():
    return f"{window.Date.new().toISOString().replace("T"," ").split(".")[0]}"

async def foo():
    global tick
    global last_time
    while True:
        await window.sleep(1)
        tick += 1
        current = now()
        if current != last_time:
            last_time = current
            rate = tick
            tick = 0
        display(f"real time {last_time}", target="output1", append=False)
        display(f'ticks per second: {rate}',target = "meter", append=False)

await foo()