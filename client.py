import socket
from threading import Thread

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
print("Connecting to server...")
client.connect(('localhost', 9999))
print("Connected!")

def signup():
    print("CREATING NEW ACCOUNT")
    username = input("Username: ")
    password = input("Password: ")
    
    client.send(f"1|{username}|{password}".encode())

def login():
    print("LOGIN")
    username = input("Username: ")
    password = input("Password: ")
    
    client.send(f"2|{username}|{password}".encode())
    
def read():
    while True:
        try:
            data = client.recv(1024).decode()
            if not data:
                break
            print(f"\n{data}")
        except:
            print("Disconnected from server.")
            break

def write():
    while True:
        try:
            msg = input()
            if msg == '1':
                signup()
            elif msg == '2':
                login()
            else:
                if msg =='/viewall':
                    client.send(f"CO1|viewall".encode())
                
                else:
                    client.send(msg.encode())
            

        except:
            
            break

def main():
    print("Commands:\nEnter '1' to Signup\nEnter '2' to Login\nType anything else to chat")
    Thread(target=read, daemon=True).start()
    another_thread=Thread(target=write)
    another_thread.start()
    another_thread.join()


if __name__ == "__main__":
    main()