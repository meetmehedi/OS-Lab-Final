!/bin/bash

read -p "Enter first number: " a
read -p "Enter second number: " b

# Addition
echo "Addition: $((a + b))"

# Subtraction
echo "Subtraction: $((a - b))"

# Multiplication
echo "Multiplication: $((a * b))"

# Division
if [ $b -ne 0 ]; then
    echo "Division: $((a / b))"
else
    echo "Division: Cannot divide by zero"
fi

# Modulus--
if [ $b -ne 0 ]; then
    echo "Modulus: $((a % b))"
else
    echo "Modulus: Cannot compute modulus by zero"
fi

# Increment Operator
temp=$a
((temp++))
echo "Increment $a: $temp"

# Decrement Operator
temp=$a
((temp--))
echo "Decrement $a: $temp"
