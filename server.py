from socket import *

# Create a TCP server socket
# Code Start

# Code End

while True:
    # Establish the connection
    print("The server is ready to receive")
    connectionSocket, addr =  # Code Start #Code End
    try:
        message = connectionSocket.recv(1024).decode()
        filename = message.split()[1]
        f = open("./html_files/" + filename[1:])
        outputdata = f.read()
        # Send HTTP OK and the Set-Cookie header into the socket
        # set the cookie to whatever value you'd like
        # Code Start

        # Code End
        # Send the content of the requested file to the client
        for i in range(0, len(outputdata)):
            connectionSocket.send(outputdata[i].encode())
        # Close the socket
        # Code Start

        # Code End
    except IOError:
        print("Hi")
        # Send HTTP NotFound response
        # Code Start
        # Code End
        # Close the socket
        # Code Start
        # Code End


serverSocket.close()
