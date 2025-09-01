import socket
import sys

if len(sys.argv) < 2:
    print("Uso: py consulta.py dominio.com")
    sys.exit(1)

dominio = sys.argv[1]


s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.connect(("whois.iana.org", 43))
s.sendall((dominio + "\r\n").encode("utf-8"))

resposta = b""
while True:
    data = s.recv(4096)
    if not data:
        break
    resposta += data
s.close()


resposta_lista = resposta.decode("utf-8", errors="ignore").split()
refer = resposta_lista[19]  # <- aqui você fixou posição 19


s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.connect((refer, 43))
s.sendall((dominio + "\r\n").encode("utf-8"))


resposta_final = b""
while True:
    data = s.recv(4096)
    if not data:
        break
    resposta_final += data
s.close()


print(resposta_final.decode("utf-8", errors="ignore"))