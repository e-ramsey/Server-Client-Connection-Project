####### Elijah Ramsey - Project 1 - 10.6.2024 ########


import socket
import struct

def unpack_packet(conn, header_format):
 # TODO: Implement header unpacking based on received bytes
  #header_size = struct.calcsize(header_format)
  #header_data = conn.recv(header_size)
  header_data = conn.recv(struct.calcsize(header_format))
  unpacked_data = struct.unpack(header_format, header_data)
 
 # TODO: Create a string from the header fields

  packet_header_as_string = f"Version: {unpacked_data[0]}, Header Length: {unpacked_data[1]}, Service Type: {payload_string[2]}, Payload Length: {payload_string[3]}"
 
 # return the string - this will be the payload
  return packet_header_as_string
  #return unpacked_data

if __name__ == '__main__':
  host = 'localhost'
  port = 12345
 
 # Fixed length header -> Version (1 byte), Header Length (1 byte), Service Type (1 byte), Payload Lengt$
header_format = '!BBBH'


# TODO: Specify the header format using "struct"

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
  s.bind((host, port))
  s.listen(5)
  print(f"Server listening on {host} : {port}")

  conn, addr = s.accept()
  print(conn, addr)
  with conn:
    print(f"Connected by: {addr}")
    while True:
      try:
       # TODO: Receive and unpack packet using the unpack_packet function
        payload_string = unpack_packet(conn, header_format)

        packet_header_as_string = f"Version: {payload_string[0]}, Header Length: {payload_string[1]}, Service Type: {payload_string[2]}, Payload Length: {payload_string[3]}"

        print(packet_header_as_string)

        print(f"Received: {payload_string[3]}")

       # detail_data = conn.recv(payload_string[payload_length])

          #TODO: create header
        version = int(payload_string[0])
        header_length = int(payload_string[1])
        service_type = int(payload_string[2])
        payload_length = int(payload_string[3])
    
        detail_data = conn.recv(payload_string[payload_length:])

        print(f"{detail_data}")

        #TODO: add payload
        header = struct.pack(header_format, version, header_length, service_type, payload_length)

        if service_type == 1:
          packet = header + struct.pack('!I', int(detail_data))
        elif service_type == 2:
          packet = header + struct.pack('!f', float(detail_data))
        elif service_type == 3:
          packet = header + detail_data.encode('utf-8')
        #header = struct.pack(header_format, version, header_length, service_type, payload_length)
        # Send to the client
        conn.sendall(packet)

      except Exception as e:
        print("Connection closed or an error occurred: {e}")
        conn.close()
        break
