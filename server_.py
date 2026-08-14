
import socket
import store_data
from threading import Thread

conn = store_data.connect()
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1) 
server.bind(("0.0.0.0", 9999))
server.listen()

online_users = {}  



def handle_signup(client, data_str):
    parts = data_str.split("|")
    if len(parts) == 3:
        username, password = parts[1], parts[2]
        if store_data.add_value(conn, username, password):
            client.send("Signup successful! You can now log in.\n".encode())
        else:
            client.send("Signup failed: Username already exists.\n".encode())

def handle_login(client, data_str):
    parts = data_str.split("|")
    if len(parts) == 3:
        username, password = parts[1], parts[2]
        if store_data.get_value(conn, username, password):
            online_users[username] = client
            client.send(f"SUCCESS: Welcome {username}!\n".encode())
            return username
        else:
            client.send("ERROR: Invalid credentials.\n".encode())
    return None


def broadcast(sender_name, msg):
    for username, client_socket in list(online_users.items()):
        if username != sender_name:
            try:
                client_socket.send(f"{sender_name}: {msg}\n".encode())
            except:
                client_socket.close()
                del online_users[username]
                client.send(f"{username} has disconted")

def client_handler(client):
    current_user = None
    while True:
        try:
            data = client.recv(1024).decode()
            if not data:
                break
            if data.startswith('CO1'):
                handle_command(client,data)
            if data.startswith('1|'):
                handle_signup(client, data)
            elif data.startswith('2|'):
                user = handle_login(client, data)
                if user:
                    current_user = user
            
            else:
                if current_user:
                    broadcast(current_user, data)
                else:
                    client.send("Please log in first!\n".encode())
                    
                                          
        except Exception as e:
            break

    if current_user and current_user in online_users:
        del online_users[current_user]
    client.close()
def handle_command(client,data_command):
    part=data_command.split("|")
    if len(part)==2:
        command=part[1]
        if command =='viewall':
            mesu=" ".join(online_users.keys())
            final_mesu=str(mesu)
            if muse:
                client.send(final_mesu.encode())
            else:
                client.send("no users are online".encode())

def main():
    print("Server running on port")
    try:
        while True:
            client, addr = server.accept()
            print(f"Connection established with {addr}")
            Thread(target=client_handler, args=(client,), daemon=True).start()
    except KeyboardInterrupt:
        print("Server shutting down.")
    finally:
        server.close()

if __name__ == "__main__":
    main()
    

            
    
