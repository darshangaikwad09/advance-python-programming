import threading
import time

data = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100]


# Task 1: Calculate sum
def sum_numbers():
    print("Thread 1: Calculating sum...")
    time.sleep(1)
    total = sum(data)
    print(f"Thread 1: Sum = {total}")


# Task 2: Find even numbers
def even_numbers():
    print("Thread 2: Finding even numbers...")
    time.sleep(1)
    even = [num for num in data if num % 2 == 0]
    print(f"Thread 2: Even Numbers = {even}")


# Task 3: Find odd numbers
def odd_numbers():
    print("Thread 3: Finding odd numbers...")
    time.sleep(1)
    odd = [num for num in data if num % 2 != 0]
    print(f"Thread 3: Odd Numbers = {odd}")


# Task 4: Calculate squares
def square_numbers():
    print("Thread 4: Calculating squares...")
    time.sleep(1)
    squares = [num ** 2 for num in data]
    print(f"Thread 4: Squares = {squares}")


# Creating multiple threads
thread1 = threading.Thread(target=sum_numbers)
thread2 = threading.Thread(target=even_numbers)
thread3 = threading.Thread(target=odd_numbers)
thread4 = threading.Thread(target=square_numbers)


# Starting all threads
print("Main Thread: Starting multiple threads...\n")

thread1.start()
thread2.start()
thread3.start()
thread4.start()


# Waiting for all threads to finish
thread1.join()
thread2.join()
thread3.join()
thread4.join()

print("\nMain Thread: All tasks completed successfully!")
