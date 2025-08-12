import multiprocessing
import subprocess

# To run Tony
def startTony():
    print("Process 1 is running.")
    from main import start
    start()

# To run hotword
def listenHotword():
    print("Process 2 is running.")
    from engine.fetures import hotword
    hotword()

if __name__ == '__main__':
    # Run the device connection setup
    subprocess.call([r'device.bat'])

    # Start both processes
    p1 = multiprocessing.Process(target=startTony)
    p2 = multiprocessing.Process(target=listenHotword)

    p1.start()
    p2.start()

    p1.join()

    if p2.is_alive():
        p2.terminate()
        p2.join()

    print("system stop")
