def factorial(n: int) -> int:
	"""Return factorial of a non-negative integer n."""
	if n < 0:
		raise ValueError("n must be non-negative")
	result = 1
	for i in range(2, n + 1):
		result *= i
	return result


if __name__ == "__main__":
	try:
		s = input("Enter a non-negative integer: ").strip()
		num = int(s)
		print(factorial(num))
	except ValueError:
		print("Invalid input. Please enter a non-negative integer.")
