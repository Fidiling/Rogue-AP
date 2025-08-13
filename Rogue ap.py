Python 3.12.1 (tags/v3.12.1:2305ca5, Dec  7 2023, 22:03:25) [MSC v.1937 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
>>> import network
... import socket
... import time
... 
... # ===== 1. Start Access Point =====
... ap = network.WLAN(network.AP_IF)
... ap.config(essid="Free_Public_WiFi")  # Open network
... ap.active(True)
... 
... print("Starting Access Point...")
... while not ap.active():
...     time.sleep(1)
... print("AP Active:", ap.ifconfig())
... 
... # ===== 2. Create Web Server =====
... addr = socket.getaddrinfo('0.0.0.0', 80)[0][-1]
... server = socket.socket()
... server.bind(addr)
... server.listen(1)
... 
... print("Web server running, waiting for connections...")
... 
... # ===== 3. Main Loop =====
... while True:
...     try:
...         cl, addr = server.accept()
...         print("Client connected from", addr)
...         request = cl.recv(1024)
... 
...         # Serve HTML File
...         try:
...             with open("login.html", "r") as f:
...                 html = f.read()
...         except:
...             html = "<html><body><h1>Login page missing!</h1></body></html>"
... 
...         cl.send(b"HTTP/1.1 200 OK\r\nContent-Type: text/html\r\n\r\n")
        cl.send(html)
        cl.close()

    except Exception as e:
