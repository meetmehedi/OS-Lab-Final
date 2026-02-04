!/bin/bash

# a. read user input into a variable
echo "Enter your name:"
read user_name
echo "Hello, $user_name!"

# b. print statement and input on same line
read -p "Enter your age: " user_age
echo "You are $user_age years old."

# c. take a silent input using read command
read -s -p "Enter your secret password: " password
echo -e "\nInput received silently."
