# Question 1
# Design a Python application that creates two threads named
# Prime and NonPrime
#
# Both threads should accept a list of integers
#
# The Prime thread should display all prime numbers
# from the list
#
# The NonPrime thread should display all non-prime
# numbers from the list


import threading


def CheckPrime(No):

    if(No <= 1):
        return False

    for i in range(2, (No // 2) + 1):
        if(No % i == 0):
            return False

    return True


def Prime(Data):

    print("Prime numbers are :")

    for Value in Data:
        if(CheckPrime(Value)):
            print(Value)


def NonPrime(Data):

    print("Non-prime numbers are :")

    for Value in Data:
        if(CheckPrime(Value) == False):
            print(Value)


def main():

    Data = []

    Size = int(input("Enter number of elements : "))

    print("Enter the elements :")

    for i in range(Size):
        No = int(input())
        Data.append(No)

    T1 = threading.Thread(target=Prime, args=(Data,), name="Prime")
    T2 = threading.Thread(target=NonPrime, args=(Data,), name="NonPrime")

    T1.start()
    T2.start()

    T1.join()
    T2.join()

    print("Exit from main")


if __name__ == "__main__":
    main()

# Question 2
# Design a Python application that creates two threads
#
# Thread 1 should calculate and display the maximum
# element from a list
#
# Thread 2 should calculate and display the minimum
# element from the same list
# The list should be accepted from the user


import threading


def Maximum(Data):

    print("Maximum element is :", max(Data))


def Minimum(Data):

    print("Minimum element is :", min(Data))


def main():

    Data = []

    Size = int(input("Enter number of elements : "))

    print("Enter the elements :")

    for i in range(Size):
        No = int(input())
        Data.append(No)

    T1 = threading.Thread(target=Maximum, args=(Data,), name="Maximum")
    T2 = threading.Thread(target=Minimum, args=(Data,), name="Minimum")

    T1.start()
    T2.start()

    T1.join()
    T2.join()

    print("Exit from main")


if __name__ == "__main__":
    main()


# Question 3
# Design a Python application where multiple threads
# update a shared variable.
#
# Use a Lock to avoid race conditions.
#
# Each thread should increment the shared counter
# multiple times.
#
# Display the final value of the counter after all
# threads complete execution.


import threading

Counter = 0
LockObj = threading.Lock()


def Increment():

    global Counter

    for i in range(100000):
        LockObj.acquire()

        Counter = Counter + 1

        LockObj.release()


def main():

    T1 = threading.Thread(target=Increment)
    T2 = threading.Thread(target=Increment)
    T3 = threading.Thread(target=Increment)

    T1.start()
    T2.start()
    T3.start()

    T1.join()
    T2.join()
    T3.join()

    print("Final value of Counter :", Counter)


if __name__ == "__main__":
    main()



# Question 4 
# Design a Python application that creates two threads
#
# Thread 1 should compute the sum of elements from a list
#
# Thread 2 should compute the product of elements from the same
# list
# Return the results to the main thread and display them

import threading


SumResult = 0
ProductResult = 1


def SumElements(Data):

    global SumResult

    Sum = 0

    for Value in Data:
        Sum = Sum + Value

    SumResult = Sum


def ProductElements(Data):

    global ProductResult

    Product = 1

    for Value in Data:
        Product = Product * Value

    ProductResult = Product


def main():

    Data = []

    Size = int(input("Enter number of elements : "))

    print("Enter the elements :")

    for i in range(Size):
        No = int(input())
        Data.append(No)

    T1 = threading.Thread(target=SumElements, args=(Data,), name="SumThread")
    T2 = threading.Thread(target=ProductElements, args=(Data,), name="ProductThread")

    T1.start()
    T2.start()

    T1.join()
    T2.join()

    print("Sum of elements :", SumResult)
    print("Product of elements :", ProductResult)

    print("Exit from main")


if __name__ == "__main__":
    main()