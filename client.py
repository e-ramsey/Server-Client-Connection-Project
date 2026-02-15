###### Elijah Ramsey - Project 1 - 10.6.2024 ########

import argparse
import socket
import struct

def create_packet(version, header_length, service_type, payload):
 # TODO: Implement packet creation based on parameters
    if service_type == 1: #Payload is int
       payload_data = struct.pack('!I', int(payload))  # Pack as unsigned int
    elif service_type == 2:  # Payload is float
       payload_data = struct.pack('!f', float(payload))  # Pack as float
    elif service_type == 3:  # Payload is string
       payload_data = payload.encode('utf-8')  # Encode string to bytes
    else:
       raise ValueError("Invalid service type")

    payload_length = len(payload_data)

    # Create the fixed-length header
    header = struct.pack('!BBBH', version, header_length, service_type, payload_length)

    # Combine header and payload
    packet = header + payload_data
    print(packet)
    return packet

if __name__ == '__main__':
 parser = argparse.ArgumentParser(description="Client for packet creation and sending.")
 parser.add_argument('--version', type=int, required=True, help='Packet version')
 parser.add_argument('--header_length', type=int, required=True, help='Length of the packet header')
 parser.add_argument('--service_type', type=int, required=True, help='Service type of the payload (1 for int, 2 for float, 3 for string)')
 parser.add_argument('--payload', type=str, required=True, help='Payload to be packed into the packet')
 parser.add_argument('--host', type=str, default='localhost', help='Server host')
 parser.add_argument('--port', type=int, default=12345, help='Server port')
 args = parser.parse_args()

 
# TODO: Create and send packet using the create_packet function
print(args)
packet = create_packet(args.version, args.header_length, args.service_type, args.payload)
 
 #TODO: connect to the server

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
   s.connect((args.host, args.port))
   s.sendall(packet)
 #TODO: send the packet
#s.sendall(packet)

 #TODO: recive the packet 
   response_payload = s.recv(struct.calcsize('!BBBH'))  # Receive the fixed-length header (3 bytes + 2 bytes for payload length) 

# Unpack the response header
   version_raw, header_length_raw, service_type_raw, payload_length_raw = struct.unpack('!BBBH', response_payload)
   version = s.ntohs(version_raw)
   header_length = s.ntohs(header_length_raw)
   service_type = s.ntohs(service_type_raw)
   payload_length = s.ntohs(payload_length_raw)

 #TODO: prints header 
   print(f"Received Header - Version: {version}, Header Length: {header_length}, Service Type: {service_type}, Payload Length: {payload_length}")

# Receive the payload
   payload = s.recv(payload_length).decode()

 #TODO: prints payload
  # Print the received payload based on service type
   if service_type == 1:
      #received_payload = response_payload
      received_payload = struct.unpack('!I', payload)
      print(f"Received Payload (int): {received_payload}")
   elif service_type == 2:
     # received_payload = response_payload
      received_payload = struct.unpack('!f', payload)
      print(f"Received Payload (float): {received_payload}")
   elif service_type == 3:
      #received_payload = response_payload
      received_payload = struct.decode('utf-8') 
      print(f"Received Payload (string): {received_payload}")

s.close()

