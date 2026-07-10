# Question 1
# Design a Python application that creates two separate threads
# named Even and Odd
#
# The Even thread should display the first 10 even numbers
# The Odd thread should display the first 10 odd numbers
#
# Both threads should execute independently using the threading
# module
# Ensure proper thread creation and execution


import threading


def DisplayEven():

    print("Even thread started...")

    for i in range(2, 21, 2):
        print(i)

    print("Even thread completed...")


def DisplayOdd():

    print("Odd thread started...")

    for i in range(1, 20, 2):
        print(i)

    print("Odd thread completed...")


def main():

    print("Inside main")

    Even = threading.Thread(target = DisplayEven, name = "Even")
    Odd = threading.Thread(target = DisplayOdd, name = "Odd")

    Even.start()
    Odd.start()

    Even.join()
    Odd.join()

    print("Exit from main")


if __name__ == "__main__":
    main()


# Question 2
# Design a Python application that creates two threads named
# EvenFactor and OddFactor
#
# Both threads should accept one integer number as a parameter
#
# EvenFactor thread should:
#    Identify all even factors of the given number
#    Calculate and display the sum of even factors
#
# OddFactor thread should:
#   Identify all odd factors of the given number
#   Calculate and display the sum of odd factors
#
# After both threads complete execution, the main thread should
# display the message:
# Exit from main


import threading


def EvenFactor(No):

    Sum = 0

    print("Even factors are :")

    for i in range(1, No + 1):
        if (No % i == 0) and (i % 2 == 0):
            print(i)
            Sum = Sum + i

    print("Sum of even factors :", Sum)


def OddFactor(No):

    Sum = 0

    print("Odd factors are :")

    for i in range(1, No + 1):
        if (No % i == 0) and (i % 2 != 0):
            print(i)
            Sum = Sum + i

    print("Sum of odd factors :", Sum)


def main():

    Value = int(input("Enter number : "))

    T1 = threading.Thread(target=EvenFactor, args=(Value,), name="EvenFactor")
    T2 = threading.Thread(target=OddFactor, args=(Value,), name="OddFactor")

    T1.start()
    T2.start()

    T1.join()
    T2.join()

    print("Exit from main")


if __name__ == "__main__":
    main()


#  Question 3
# Design a Python application that creates two threads named
# EvenList and OddList
#
# Both threads should accept a list of integers as input
#
# EvenList thread should:
#    Extract all even elements from the list
#    Calculate and display their sum
#
# OddList thread should:
#    Extract all odd elements from the list
#    Calculate and display their sum
# Threads should run concurrently


import threading


def EvenList(Data):

    Sum = 0

    print("Even elements are :")

    for Value in Data:
        if(Value % 2 == 0):
            print(Value)
            Sum = Sum + Value

    print("Sum of even elements :", Sum)


def OddList(Data):

    Sum = 0

    print("Odd elements are :")

    for Value in Data:
        if(Value % 2 != 0):
            print(Value)
            Sum = Sum + Value

    print("Sum of odd elements :", Sum)


def main():

    Data = []

    Size = int(input("Enter number of elements : "))

    print("Enter the elements : ")

    for i in range(Size):
        Value = int(input())
        Data.append(Value)

    T1 = threading.Thread(target=EvenList, args=(Data,), name="EvenList")
    T2 = threading.Thread(target=OddList, args=(Data,), name="OddList")

    T1.start()
    T2.start()

    T1.join()
    T2.join()

    print("Exit from main")


if __name__ == "__main__":
    main()


#  Question 4
# Design a Python application that creates three threads named
# Small, Capital, and Digits
#
# All threads should accept a string as input
# Small thread should count and display the number of
# lowercase characters
#
# Capital thread should count and display the number of
# uppercase characters
#
# Digits thread should count and display the number of
# numeric digits
#
# Each thread must also display:
#    Thread ID
#    Thread Name


import threading


def Small(String):

    Count = 0

    print("Thread ID :", threading.get_ident())
    print("Thread Name :", threading.current_thread().name)

    for ch in String:
        if ch.islower():
            Count = Count + 1

    print("Number of lowercase characters :", Count)
    print()


def Capital(String):

    Count = 0

    print("Thread ID :", threading.get_ident())
    print("Thread Name :", threading.current_thread().name)

    for ch in String:
        if ch.isupper():
            Count = Count + 1

    print("Number of uppercase characters :", Count)
    print()


def Digits(String):

    Count = 0

    print("Thread ID :", threading.get_ident())
    print("Thread Name :", threading.current_thread().name)

    for ch in String:
        if ch.isdigit():
            Count = Count + 1

    print("Number of digits :", Count)
    print()


def main():

    Value = input("Enter a string : ")

    T1 = threading.Thread(target=Small, args=(Value,), name="Small")
    T2 = threading.Thread(target=Capital, args=(Value,), name="Capital")
    T3 = threading.Thread(target=Digits, args=(Value,), name="Digits")

    T1.start()
    T2.start()
    T3.start()

    T1.join()
    T2.join()
    T3.join()

    print("Exit from main")


if __name__ == "__main__":
    main()


#  Question 5
#
# Design a Python application that creates two threads named
# Thread1 and Thread2
#
# Thread1 should display numbers from 1 to 50
#
# Thread2 should display numbers from 50 to 1
#
# After the execution of Thread1 gets completed, Thread2 should
# start execution. Display the execution of both the threads
# Use join() method to synchronize both the threads


import threading


def DisplayAscending():

    print("Thread1 started...")

    for i in range(1, 51):
        print(i)

    print("Thread1 completed...")


def DisplayDescending():

    print("Thread2 started...")

    for i in range(50, 0, -1):
        print(i)

    print("Thread2 completed...")


def main():

    print("Inside main")

    Thread1 = threading.Thread(target=DisplayAscending, name="Thread1")
    Thread2 = threading.Thread(target=DisplayDescending, name="Thread2")

    Thread1.start()

    Thread1.join()

    Thread2.start()

    Thread2.join()

    print("Exit from main")


if __name__ == "__main__":
    main()