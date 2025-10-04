from socket import *

# Create a TCP server socket
# Code Start
serverPort = 12345
serverSocket = socket(AF_INET, SOCK_STREAM);
serverSocket.bind(('', serverPort))
serverSocket.listen(1);
print('Server listening')
# Code End

while True:
    # Establish the connection
    print("The server is ready to receive")
    connectionSocket, addr = serverSocket.accept() # Code Start #Code End
    try:
        message = connectionSocket.recv(1024).decode()
        filename = message.split()[1]
        f = open("./html_files/" + filename[1:])
        outputdata = f.read()
        # Send HTTP OK and the Set-Cookie header into the socket
        # set the cookie to whatever value you'd like
        # Code Start
        status = "HTTP/1.1 200 OK\n"
        connectionSocket.send(status.encode())
        cookie = "Set-Cookie: thecookie=meowmeow\n"
        connectionSocket.send(cookie.encode())

        # separate headers with newline
        connectionSocket.send("\n".encode())
        # Code End
        # Send the content of the requested file to the client
        connectionSocket.send(outputdata.encode())
        # Close the socket
    except IOError:
        print("Hi")
        # Send HTTP NotFound response
        # Code Start
        error_status = "HTTP/1.1 404 NotFound"
        for i in range(0, len(error_status)):
            connectionSocket.send(error_status[i].encode())
        # Code End

    # Close the socket
    finally:
        connectionSocket.close()

serverSocket.close()
