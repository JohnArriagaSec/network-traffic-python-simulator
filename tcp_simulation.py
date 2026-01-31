import time
import random

HOST_NUMBER = random.randint(0,255)

CLIENTS = [f"192.168.1.{HOST_NUMBER}",f"192.168.1.{HOST_NUMBER}",f"192.168.1.{HOST_NUMBER}" ]
PORT = random.randint(80, 89)

LISTENING_CLIENTS = [f"192.168.1.{HOST_NUMBER}:{PORT}",f"192.168.1.{HOST_NUMBER}:{PORT}",f"192.168.1.{HOST_NUMBER}:{PORT}"]

SERVER = f"93.184.216.{HOST_NUMBER}:{PORT}"


PORT = random.randint(80, 89)

SERVER_PORT = 80



print(f"SERVER is LISTENING ON PORT:{PORT}")
while True:
    PORT = random.randint(80, 89)
    if PORT == SERVER_PORT:
        while True:
            print("SERVER FOUND CLIENT")
            print(f"{LISTENING_CLIENTS} CLIENT SENDS SYN")
            time.sleep(2)
            print(f"{SERVER} SERVER RECEIVES SYN")
            time.sleep(2)
            print(f"{SERVER} SERVER SENDS SYN")
            time.sleep(2)
            print(f"{SERVER} SERVER SENDS ACK")
            time.sleep(2)
            print(f"{LISTENING_CLIENTS} CLIENT RECEIVES SYN")
            time.sleep(2)
            print(f"{LISTENING_CLIENTS} CLIENT RECEIVES ACK")
            time.sleep(2)
            print(f"{LISTENING_CLIENTS} CLIENT SENDS ACK")
            time.sleep(2)
            print(f"{SERVER} SERVER RECEIVES ACK")
            time.sleep(2)
            print(f"{LISTENING_CLIENTS} ESTABLISHED CONNECTION WITH {SERVER}")
            if random.randint(1,6) == 3:
                print("PACKET LOST")
            else:
                print("DATA SENT! %$#$@(%y#$jkfsdhkgfskdjFYH THIS IS ENCRYPTED!")

        
            


