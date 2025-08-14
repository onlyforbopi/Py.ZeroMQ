import zmq

context = zmq.Context()
socket = context.socket(zmq.PUB)
socket.bind("tcp://*:5555")

print("Publisher started...")

while True:
    msg = input("Publish message: ")
    socket.send_string(msg)
