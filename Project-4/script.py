class NumberMachine:
    """
    A class that performs transformations on a five-digit number in three ways.
    """
    def __init__(self, number: int):
        """
        Initialize the NumberMachine object.

        Args:
            number (int): A five-number.
        """
        if not 10000 <= number <= 99999:
            raise ValueError("Input must be a five-digit number")
        self.number = number

    def reverse_number(self):
        """
        Reverse the digits of the number.

        Returns:
            int: The reversed number.
        """
        num = self.number
        reverse_number = 0

        for i in range(5):
            digit = num % 10
            reverse_number = reverse_number * 10 + digit
            num //= 10

        return reverse_number

    def sum_digits(self):
        """
        Calculate the sum of the digits.

        Returns:
            int: Sum of digits.
        """
        num = self.number
        total = 0

        for i in range(5):
            total += num % 10
            num //= 10

        return total
    
    def increment_digits(self):
        """
        Increment each digit of the number by 1.

        If a digit becomes 10, it wraps around to 0.

        Returns:
            int: The new transformed number.
        """
        num = self.number
        result = 0
        multiplier = 1

        for i in range(5):
            digit = num % 10
            digit = (digit + 1) % 10
            result += digit * multiplier
            multiplier *= 10
            num //= 10

        return result
    
number = int(input("Please enter a 5 digit number: "))

nm = NumberMachine(number)

print("Reversed:", nm.reverse_number())
print("Sum:", nm.sum_digits())
print("Incremented:", nm.increment_digits())
