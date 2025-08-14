digit = input("dial the code: ")
codes = "*555#"

while digit == codes:
	print('''
		1. buy Airtime
	 	2. buy data
		3. borrow 
		4. check balance
		5. stop
	       
		 '''		)
	command = input("enter a command: " )
	if command == "1":
		print('''
			Select amount you want to buy:
			1. 500
			2. 1000
			''')
	elif command == "2":
		print(''' 
			Select data bundle:
			1. 1GB - 500
			2. 2Gb - 1000
			''')
	elif command == "3":
		print('''
			Select the amount to borrow:
			1. 500
			2. 1000
			''')
	elif command == "4":
		print("Your current balance is 1,000")
	elif command == "5":
		print("Session ended.")
		break
	else:
		print("Invalid command. Try again")
else:
	print("Invalid USSD code")
