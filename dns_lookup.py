import socket


	domain = input("Enter Domain: ")
try:
	ip = socket.gethostbyname(domain)
	print('====================')
	print('DNS Lookup Tool')
	print("====================")

	print("Domain:", domain)
	print("IP Address:", ip)
except socket.gaierror:
	print("Could not resolve domain.")
