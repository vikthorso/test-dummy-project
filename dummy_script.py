#!/usr/bin/env python3
"""
Dummy Script for Test Project
Simple functions to demonstrate basic Python capabilities.
"""

import math
import sys


def factorial(n: int) -> int:
    """Calculate factorial of a number."""
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers")
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result


def fibonacci(n: int) -> list:
    """Generate Fibonacci sequence up to n terms."""
    if n <= 0:
        return []
    elif n == 1:
        return [0]
    
    sequence = [0, 1]
    for _ in range(2, n):
        sequence.append(sequence[-1] + sequence[-2])
    return sequence[:n]


def is_prime(n: int) -> bool:
    """Check if a number is prime."""
    if n <= 1:
        return False
    if n <= 3:
        return True
    if n % 2 == 0 or n % 3 == 0:
        return False
    
    i = 5
    while i * i <= n:
        if n % i == 0 or n % (i + 2) == 0:
            return False
        i += 6
    return True


def format_text(text: str, style: str = "normal") -> str:
    """Format text in different styles."""
    styles = {
        "normal": text,
        "upper": text.upper(),
        "lower": text.lower(),
        "title": text.title(),
        "reverse": text[::-1]
    }
    return styles.get(style, text)


def main():
    """Main function to demonstrate script capabilities."""
    print("=" * 50)
    print("Dummy Script - Test Project")
    print("=" * 50)
    
    # Demonstrate factorial
    print("\n🔢 Factorial Examples:")
    for num in [0, 1, 5, 7]:
        print(f"  {num}! = {factorial(num)}")
    
    # Demonstrate Fibonacci
    print("\n🐇 Fibonacci Sequences:")
    for terms in [1, 5, 10]:
        fib_seq = fibonacci(terms)
        print(f"  First {terms} terms: {fib_seq}")
    
    # Demonstrate prime checking
    print("\n🔢 Prime Number Check:")
    test_numbers = [2, 3, 4, 17, 21, 29]
    for num in test_numbers:
        prime_status = "✓ Prime" if is_prime(num) else "✗ Not Prime"
        print(f"  {num}: {prime_status}")
    
    # Demonstrate text formatting
    print("\n📝 Text Formatting:")
    sample_text = "Hello from OpenClaw GitHub Test"
    for style in ["normal", "upper", "lower", "title", "reverse"]:
        formatted = format_text(sample_text, style)
        print(f"  {style:>7}: {formatted}")
    
    print("\n" + "=" * 50)
    print("✅ Script execution completed successfully!")
    print("=" * 50)


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"❌ Error: {e}", file=sys.stderr)
        sys.exit(1)