class CustomClass:
    def __init__(self):
        pass

# Q 1. Write a Python program to reverse a string.

    def reverse_string(self,string:str)-> str:
        """
        Reverse the string given by the user.

        Parameters:
            string(str): The string to be reversed.

        Returns :
            str : The Reversed String.

        Raises:
            TypeError: If input is not a string.
        """

        # Validate that input is a string.
        # string = "python"
        if not isinstance(string,str):
            raise TypeError("Input must be string")

        # Logic
        rev_str = ""

        for char in string:
            rev_str = char + rev_str

        return rev_str

# Q2. Write a Python program to find the largest element in a list.

    def largest_item(self,List1:list)-> int:

        """

        Find the largest element in a list.

        Parameters :
            List1(list) : The list of elements.

        Returns :
            int : The largest Element of the list.

        Raises :
            TypeError : If input is not a list.
        
        """

        # Validate if input is a list or not
        
        if not isinstance(List1,list):
            raise TypeError("Enter list")

        # Logic
        
        Largest=List1[0]

        for item in List1:
            if item>Largest:
                Largest=item
        return Largest

# Q3. Write a Python program to check whether a number is prime or not.

    def prime_no(self, user_num:int)->bool:


        """

        Checks whether a number is prime or non prime.

        Parameters: 
            user_num(int): The number givrn as input.

        Returns: 
            bool: Whether the number is prime or not.

        Raises: 
            TypeError: If the input is not an integer.
            ValueError; If the number is less than 2.
            
        
        """
        # Validate if input is an integer or not
        
        if not isinstance(user_num,int):
            raise TypeError("This is the Main type error")

        # Validate that number is greater than 2
        
        if user_num < 2:
            raise ValueError("This is the value error")

        # Logic

        for i in range(2,user_num):

            if user_num%i==0:
                return False
                
            
        else:
            return True

# Q4. Write a Python program to find all the prime numbers between two numbers.

    def prime_numbers_between(self, a:int, b:int)->list:

        """
        
        Finds all the prime number between 100 and 200.

        Parameters: 
            a(int): The lower limit.
            b(int): The Upper limit.

        Returns:
            list: The list of prime numbers returned.

        Raises:
            TypeError: If the input number is not an integer.
            ValueError: If the input is less than 2.
            ValueError: If upper limit is smaller than lower limit.
            
        """
        # Validate that the inputs are integers

        if not isinstance(a,int) or not isinstance(b,int):
            raise TypeError("a or b is not an int")

        # Validate that the inputs are greater than 1
        
        if a <= 1 or b <=1:
            raise ValueError("a or b is less than 1")

        # Validate the upper limit and lower limit
        
        if b<a:
            raise ValueError("a and b is not correct")

        # Logic
            
        result=[]
        for i in range(a,b):
            for j in range(2,i):
                if i%j==0:
                    break
                    
            else:
            #    print(i,end=" ")
                result.append(i)

        return result

# Q5. Write a Python program to calculate the factorial of a number.


    def calculate_factorial(self, number:int)->int:


        """
        Calculates the factorial of a number.

        Parameters:
            number(int): The number to find factorial.

        Returns:
            int: The facatorial of the number.

        Raises: 
            TypeError: If the number is not an integer

            TypeError: If the number is boolean.

            ValueError: If the number is not positive.
        
        """

        # Validate that the number is an integer
        
        if not isinstance(number,int):
            raise TypeError("Number is not an integer")

        # Validate that the number is not Boolean
        
        if isinstance(number,bool):
            raise TypeError("Boolean number")
            
        # Validate that the number is positive
        
        if number <= 0:
            raise ValueError("Number is 0 or Not Non-Negative")

        # Logic

        if number == 1:
            return 1
        return number * self.calculate_factorial(number - 1)

# Q6. Write a Python program to check whether a string is a palindrome or not.


    def is_palindrome(self, word:str)->bool:

        """
        Checks the string is a palindrome or not.

        Parameters:
            word(str): The input string.

        Returns:
            bool: string is palindrome or not.

        Raises:
            TypeError: If the input is not a string.

        """

        
        # Validate that the input is a string
        
        if not isinstance(word,str):
            raise TypeError("word is not a string")

        # Logic
        
        Reverse=""
        for i in word:
            Reverse=i+Reverse

        if word==Reverse:
            return True
        else:
            return False

        
# Q7. Write a Python program to count the number of vowels in a string.

    def find_vowel(self, Word:str)->int:

        """
        Count the number of vowels in a string.

        Parameters:
            word (str):The input string.

        Returns:
            int:The number of vowels in the string.

        Raises:
            TypeError: If the input is not a string.
            ValueError: If the string is not Alphanumeric.
            
        """
        # Validate if input is string or not

        
        if not isinstance(Word,str):
            raise TypeError("Input must be a string")

        # Main Programm

        count=0
        vowel="AEIOUaeiou"
        for i in Word:
            if i in vowel:
                count+=1
        return count

# Q8. Write a Python program to find the second largest number in a list.


    def number_list(self, num:list[int])->int:
        """
        find the second largest number in a list.

        Parameters:
            num(list[int]): A list of int.

        Returns:
            int: The second largest number.

        Raises:
            TypeError: If input is not a list or elements are not inegers.
            ValueError: If the list has fewer than 2 unique numbers.
                        If all elements are identical.
                        Only two Elements and both same.
        """

        # Validate that the input is a list

        if not isinstance(num,list):
            raise TypeError("Input is not a list")

        # Validate that all elements in the list are int.

        if any(not isinstance(current_number,int) for current_number in num):
            raise TypeError("All Elements must be int")

        # Validate that list has atleast 2 Elements

        if len(num)<2:
            raise ValueError("List should contain atleast 2 Elements")

        # if second_largest == largest:
        #     raise ValueError("List must contain atleast 2 unique int")

        # Main Logic.


        if num[0] >num[1]:
            largest = num[0]
            second_largest = num[1]
        
        else:
            largest = num[1]
            second_largest = num[0]


        for current_number in num[2:]:
            if current_number>largest:
                second_largest = largest
                largest = current_number
                
            elif current_number != largest and current_number > second_largest:
                second_largest = current_number

        return second_largest


        # checks if list has atleast 2 unique elements.
        if second_largest == largest:
            raise ValueError("List must contain atleast 2 unique int")

# Q9. Write a Python program to calculate the sum of digits of an integer.

    def sum_digits(self, num:int)->int:

        """
        Calculate the sum of digits of an integer.

        Parameters:
            num(int): The number whose digits is summation.

        Returns : 
            int : The sum of digits of the integer.

        Raises:
            TypeError: If input is not an integer.
            ValueError: If input is negative integer.

        """

        # Validate that the input is an integer.

        if not isinstance(num,int):
            raise TypeError("Input must be an integer")

        # Validate that the input in non negative integer.

        if num<0:
            raise ValueError("Input must be a positive integer")

        # Logic

        Total = 0
        while num > 0:
            
            Total= Total+(num % 10)
            num = num//10

        return Total

# Q10. Write a Python program to remove duplicate elements from a list.
    
    
    from typing import List, Any

    def remove_duplicate(self, List1:List[Any]) -> List[Any]:

        """ 
        Removes duplicate elements from a list.

        Parameters:
            list1(List[Any]): The input list whose duplicate elements will be removed.

        Returns:
            list: The list with no duplicate elements.

        Raises:
            TypeError: If the input is not a list.
            ValueError: If the list is Empty
        """

        # Validate that the input is a list.

        if not isinstance(List1,list):
            raise TypeError("The input must be a list")
        # Validate list is not Empty.
        if List1==[]:
            raise ValueError("List is Empty")
        # Validate that list has more than one element.

        if len(List1) == 1:
            print("List has only one element")
            return List1

        # Logic.
            
        Result = []
        for item in List1:
            if item not in Result:
                Result.append(item)
        return Result


# Q11. Write a Python program to calculate the factorial of a number using Recursion.

    def factorial(self, number: int) -> int:

        """
        Calculate the factorial of a given number using Recursion

        Parameters:
            number(int): A non-negative integer

        Returns:
            int: Factorial of a number

        Raises:
            TypeError: If number is not an integer
            ValueError: If number is negative    
        
        """


        # Validate that the input is an integer

        if not isinstance(number,int):
            raise TypeError("Input must be integer")


        # Validate that the number is not negative

        if number < 0:
            raise ValueError("Input must be a positive integer")



        # Logic


        if number == 0 or number == 1:
            return 1

        return number * self.factorial(number-1)


# Q12. Write a Python program to count the occurrences of each character in a string.


    def count_characters(self, input_string: str) -> dict:

        """
        Function to count the occurances of each character in astring

        Args:
            input_string(str): The string whose characters are to be counted

        Returns:
            dict: A dictionary with characters as keys and their counts as values

        Returns:
            TypeError: If input is not a string.
        
        """

        # Validate that the input type

        if not isinstance(input_string,str): 
            raise TypeError("Input must be a string")

            

        
        # Logic

        
        char_count = {}
        for char in input_string.lower().replace(" ",""):
            if char in char_count:
                char_count[char] +=1
            else:
                char_count[char] =1
                
        return char_count

        

# Q13. Write a Python program to check whether two strings are anagrams or not.


    def is_anagram(self, str1: str,str2: str)-> bool:


        """
        Check whether two strings are anagrams using character counting.
        spaces are ignored and comparison is case insensitive.

        Parameters:
            str1(str): First input string
            str2(str): Second input string

        Returns:
            bool: True if the strings are anagrams, False otherwise

        Raises:
            TypeError: If either input is not a string
            
        """

        # Validate that the input is string

        if not isinstance(str1,str) or not isinstance(str2,str):
            raise TypeError("Input must be a string")

        str1 = str1.replace(" ","").lower()
        str2 = str2.replace(" ","").lower()

        if len(str1) != len(str2):
            return False

        char_count = {}


        for char in str1:
            if char in char_count:
                char_count[char] += 1

            else:
                char_count[char] = 1

        for char in str2:
            if char not in char_count:
                return False
                break
            char_count[char] -=1
            if char_count[char] < 0:

                return False
                
        else:
            return True

# Q14. Write a Python program to generate the Fibonacci series up to n terms.

    def fibonacci_series(self, n: int)-> None:
        """
        Find the fibonacci sequence

        Args:
            n(int): The number of terms to print

        Raises:
            ValueError: If n is less than or equal to 0
        """
        
        # Validate that the input is an integer
        
        if not isinstance(n,int):
            raise TypeError("n must be an int")

            
        # Validate that the input is greater than 0
        
        if n < 0:
            raise ValueError("n must be Greater than 0")

    # Logic

        
        a = 0
        b = 1
        # list1=[]
        for i in range(n):
            print(a,end = " ")
            a,b = b,a+b

# Q15. Write a Python program to check whether a year is a leap year or not.

    def is_leapyear(self, Year:int) -> bool:

        """
        Find wheter the given year is a leap year or not

        Parameters:
            Year(int): The input year

        Returns:
            bool: True if the given year is leap otherwise False

        Raises:
            TypeError: If the input is not an integer
            ValueError: If the input is not 4 digits.

        """
        # Validate that the input is an integer
        if not isinstance(Year,int):
            raise TypeError("Input must be an integer")

        # Validate that the input is valid

        if not 1000 <= Year <= 9999:
            raise ValueError("Enter Valid Input Year")


        # Logic

        if Year % 4 == 0 and Year % 100 != 0:
            return True
            
        elif Year % 400 == 0:
            return True

        else:
            return False
        

# Q16. Write a Python program to calculate the power of a number using ** operator.

    def num_power(self, x:int, y:int)-> int:

        """
        Finds x raised to the power y

        Args:
            X(int): The base number
            Y(int): The power of the number

        Returns: 
            int: The value of the number x raised to power y

        Raises: 
            TypeError: If the input is not a integer
            ValueError: If the power is negative or 0
        
        """

        # Validate that the input is an integer

        if not isinstance(x,int) or not isinstance(y,int):
            raise TypeError("Input must be a integer")

        # Validate that the input is not negative

        if y <= 0:
            raise ValueError("y must be a positive integer")

        # Logic
        Result = x

        for i in range(1,y):
            Result *= x

        return Result

# Q17. Write a Python program to generate a list of even numbers from 1 to n.

    def even_number(self, N:int) -> list:

        """
        Function to generate a list of even numbers from 1 to n

        Args:
            n(int): Upper limit

        Returns:
            list: List of even numbers from 1 to n

        Raises:
            TypeError: If input is not an integer
            ValueError: If n is less than 2
        
        """

        # Validate that the input is an integer
        
        if not isinstance(N,int):
            raise TypeError("Input must be an integer")

        # Validate that the upper limit is 2 or greater than 2

        if N <= 2:
            raise ValueError("Input must be greater than 1")

        list1 =[]
        for i in range(1,N+1):
            if i % 2 == 0:
                list1.append(i)
        print(list1)

# Q18. Write a Python program to perform binary search on a sorted list.

    def binary_search(self, sorted_list: list, Target:int) -> int:

        """
        Function to perform binary search on a sorted list.

        Args:
            sorted_list(list): A sorted list of integers.
            Target(int): The element to search for.

        Returns: 
            int: Index of the target element if found otherwise -1.

        Raises: 
            TypeError: If input is not a list or target is not an integer.
        
        """


        # Validate that the input is a list

        if not isinstance(sorted_list,list):
            raise TypeError("Input must be a list")


        # Validate that the Target is a int

        if not isinstance(Target, int):
            raise TypeError("Target must be a integer")

        # Logic

        low = 0
        high = len(sorted_list) - 1


        while low <= high:

            mid = (low + high) // 2
            if sorted_list[mid] == Target:
                return mid


            elif Target < sorted_list[mid]:
                high = mid - 1

            else:

                low = mid + 1

        return -1


# Q19. Write a Python program to reverse the order of words in a sentence.

    
    def reverse_sentence(self, sentence:str) -> str:

        """
        Reverse the order of words in a senence

        Args:
            sentence(str): Input sentence


        Returns:
            str: The sentence with reversed words

        Raises:
            TypeError: If the input is not a string

        """


        # Validate that the input is a string

        if not isinstance(sentence,str):
            raise TypeError("Input must be a string")


        # Logic

        word = ""
        word_list = []
        
        i= 0
        while i < len(sentence):
            
            if sentence[i] != " ":
                word = word + sentence[i]
                
        
            else:
                word_list.append(word)
                word = ""
                
            i += 1
        
        word_list.append(word)
        
        
        
        for i in range(len(word_list)-1,-1,-1):
        
            print(word_list[i], end=" ")

# Q20. Write a Python program to calculate the GCD of two numbers.

    def gcd(self, a:int,b:int) -> int:

        """
        Function to calculate GCD of two numbers

        Args:
            a(int): First Number
            b(int): Second number

        Returns:
            int: Greatest Common Divisor

        Raises: 
            TypeError: If inputs are not integers
            ValueError: If both numbers are zero

        """

        # Validate that the inputs are integers

        if not isinstance(a,int) or not isinstance(b,int):
            raise TypeError("Input must be integer")

        # Validate that the inputs are non zero

        if a == 0 or b == 0:
            raise ValueError("GCD is not defined for value zero")

        a,b = abs(a),abs(b)

        #Logic

        while b != 0:
            a,b = b,a%b

        return a

# Q21. Write a Python program to calculate the GCD of two numbers using recursion.


    def gcd(self, a:int,b:int) -> int:

        """
        Function to calculate GCD of two numbers

        Args:
            a(int): First Number
            b(int): Second number

        Returns:
            int: Greatest Common Divisor

        Raises: 
            TypeError: If inputs are not integers
            ValueError: If both numbers are zero

        """

        # Validate that the inputs are integers

        if not isinstance(a,int) or not isinstance(b,int):
            raise TypeError("Input must be integer")

        # Validate that the inputs are non zero

        # if a == 0 or b == 0:
        #     raise ValueError("GCD is not defined for value zero")

        a,b = abs(a),abs(b)

        #Logic

        if a == 0:
            return b
            
        return self.gcd(b%a,a)


# Q22. Write a Python program to convert a decimal number to binary.

    def decimal_to_binary(self, decimal:int) -> str:

        """
        Convert a decimal to its binary representation

        Args:
            decimal(int): Decimal number

        Returns:
            str: Binary representation
        """
        # Validate that the input is an integer

        if not isinstance(decimal,int):
            raise TypeError("Input must be an integer")

        # Logic


        if decimal == 0:
            return 0
        binary = ""

        while decimal > 0:
            remainder = decimal % 2
            binary = str(remainder) + binary
            decimal = decimal // 2
        return binary

# Q23. Write a Python program to find the intersection of two lists.

    def intersection_list(self, list1:list,list2:list) -> list:

        """

        Function to find the intersection of two lists

        Args:
            list1(list): The first input list
            list2(list): The second input list

        Returns:
            list: The intersection list

        Raises:
            TypeError: If the inputs are not lists
            ValueError: If the lists are empty

        """

        # Validate that the inputs are lists

        if not isinstance(list1,list) or not isinstance(list2,list):
            raise TypeError("Both Args must be list")

        # Validate that the lists are not empty

        if not list1 or not list2:
            raise ValueError("Input must not be empty")

        # Logic

        
        Result=[]
        for item in list1:
            if item in list2 and item not in Result:
                Result.append(item)
        print(Result)

# Q24. Write a Python program to normalize whitespace in a string.


    def normalise_whitespace(self, text: str) -> str:

        """
        Normalizes whitespaces in astring by:

        Args:
            text(str): Input string containing extra whitespace

        Returns:
            str: String with normalized whitespace


        Raises:
            TypeError: If the input is not a string
        
        """

        # Validate that the input is a str

        if not isinstance(text,str):
            raise TypeError("Input must be a string")
            
        result = ""
            
        # Logic

        prev_space = False
        for char in text.strip():
            if not char.isspace():
                result = result + char
                prev_space = False
            
                
            else:
                if prev_space == False:
                    result = result + " "
                    prev_space = True 
            
        return result

# Q25. Write a Python program to calculate the sum of elements in a list.


    def list_sum(self, list1:list) -> int:

        """
        
        Finds the sum of the elements of a list

        Args:
            list1: The list of elements

        Returns:
            int: The sum of all the list values

        Raises:
            TypeError: If the input is not a list
            
        """

        # Validate that the input is a list

        if not isinstance(list1,list):
            raise TypeError("Input must be a list")

        # Validate that the list is not empty

        if len(list1) == 0:
            raise ValueError("List can not be empty")

        
        # Logic

        if list1==[]:
            return 0

        return list1[0] + sum(list1[1:])

# Q26. Write a Python program to sort a list of integers in ascending order using the Bubble sort algorithm.


    def sort_list(self, list1: list) -> list:

        """
        Sort a list integers in ascending order using the Bubbble sort algorithm

        Parameters:
            list1(list): A list containing only integers

        Returns:
            list: The sorted list in asending order

        Raises:
            TypeError:  If the input is not a list
                        If any Element in the list is not an integer
        
        """

        # Validate that the input is a list

        if not isinstance(list1,list):
            raise TypeError("Input must be a list of integer")

        for item in list1:
            if not isinstance(item,int):
                raise TypeError("List must contain only integer")

        # Logic


        list1= [4,3,2,6,7,8,9]
        
        
        for i in range(len(list1)):

            for j in range(len(list1)-1-i):
                    
                if list1[j] > list1[j+1]:
                    list1[j],list1[j+1]=list1[j+1],list1[j]

        return list1



# ******
# Q27. Program to merge two sorted list


# Q28. Write a Python program to check if a list is sorted or not.


    def sorted_list(self, list1:list) ->bool:
    

        """
        Function to check if a list is sorted or not
        
        Parameers:
            list1(list): The input list to be checked

        Returns:
            bool: True if list is sorted otherwise False

        Raises:
            TypeError: 
        
        
        """
        # Validate that the input is list of int

        for i in range(len(list1)-1):
            if not isinstance(list1[i],int) or not isinstance(list1[i+1],int):
                raise TypeError("All elements must be int")

            
        # Logic

        if list1[i] > list1[i+1]:
            return False

        return True

# Q29. Write a Python program to count the number of occurrences of each word in a text file.

    def count_word_occurrences(self, file_path: str) -> None:

        """
        Count the number of occurrences of each word in a text file.

        Parameters:
            file_path(str): The path to the text file.
        """
        with open(file_path, "r") as file:
            text = file.read()
        # text.split()

        import string
        # print(string.punctuation)
        punct = str.maketrans("","",string.punctuation)

        clean_text = text.translate(punct)
        sentence = clean_text.lower().split()

        word_count = {}
        for i in sentence:
            if i not in word_count:
                word_count[i] = 1

            else:
                word_count[i] += 1


        for key, value in word_count.items():
            print(key,":" ,value)


# Q30. Write a Python program to find the missing number in a consecutive number list.


    def find_missing(self, list1:list) -> int:

        """
        Function to find the missing number in a consecutive number list

        Args:
            list1(list): The list of numbers

        Returns: 
            int: The missing value

        Raises:
            TypeError: If the input is not a list
            ValueError: If the list contains less than two values

        """

        # Validate that the input is a list

        if not isinstance(list1,list):
            raise TypeError("Input must be a list")

        if len(list1) < 2:
            raise ValueError("list must contain atleast two elements")

        if not all(isinstance(item,int) for item in list1):
            raise TypeError("All elements of list must be int")

        list1= sorted(list1)


        # Logic

        for item in list1:
            if list1[item+1] - list1[item] != 1:
                return list1[item] + 1

        return None


# Q31. Write a Python program to calculate the sum of squares of the first n natural numbers.

    def square_sum(self,n:int) -> int:

        
        """
        Calculate the sum of squares of the first n natural numbers

        Args:
            n(int): The natural number

        Returns:
            int: Sum of the first n natural numbers

        Raises:
            TypeError: If n is not a natural number
            ValueError: If n is not positive
        
        """


        # Validate that the input is a natural number

        if not isinstance(n,int):
            raise TypeError("Input must be an integer")

        if n < 0:
            raise ValueError("Input must be a positive integer")

        # Logic

        return (n * (n+1) * (2*n+1)//6)

    # Q32. Write a Python program to reverse the digits of an integer.

    def reverse_integer(self, n:int) -> int:

        """
        Function to Reverse the digits of an integer

        Args:
            n(int): The input integer

        Returns:
            int: The Reversed integer 

        Raises:
            TypeError: If n is not an integer
            
        """


        # Validate that the input is an integer

        if not isinstance(n,int):
            raise TypeError("n should be an integer")

        # Logic 

        
        sign = -1 if n < 0 else 1
        n = abs(n)
        reverse = 0
        while n > 0:
            
            digit = (n % 10)
            reverse = reverse * 10 + digit
            
        
            n = n // 10

        return sign*reverse

# Q33. Write a Python program to implement a stack data structure using a list.

    class Stack:
        def __init__(self):
            self.stack = []

        # push operation


        def push(self,value):
            self.stack.append(value)
            print(f"{value} pushed to stack ")

        # pop operation

        def pop(self):
            if self.is_empty():
                print("stack is empty")
                return None

            return self.stack.pop()

        # peek operation

        def peek(self):
            if self.is_empty():
                print("stack is empty")
                return None


            return self.stack[-1]
                

        def is_empty(self):
            return len(self.stack) == 0


        def __str__(self):
            return str(self.stack)


# Q34. Write a Python program to find the longest word in a string.


    def find_longest_word(self, text:str) -> list:
        
        """
        Function to find the longest word in a string

        Args:
            text(str): The input string

        Returns:
            list: The longest word(s) in the string

        Raises:
            TypeError: If the input is not a string
            ValueError: If the string is empty
        
        """

        # Validate that the input is a string

        if not isinstance(text,str):
            raise TypeError("Input must be a string")

        # Validate that the input is not empty

        if len(text) == 0:
            raise ValueError("Input must not be empty")

        # Logic

        text = "To be a good programmer is easy if you@ are consistent"
        import string
        text = text.lower()
        pattern = str.maketrans("","",string.punctuation)
        clean_text = text.translate(pattern)



        sentence = clean_text.split()


        word_count = {}

        for item in sentence:
            if item not in word_count:
                word_count[item] = len(item)




        max_len = max(word_count.values())
        longest_word =[key for key,value in word_count.items() if value == max_len]
            
        print(longest_word)



#   Q35.

#   Q36.


# Q37. Write a Python program to find all pairs of integers in a list whose sum is equal to a given target value.


    def find_pairs(self, list1: list, target: int) -> list:

        """
        Find the pairs to a given sum in a list

        Args:
            list1(list): The given list of elements
            target(int): The target sum of pairs

        Returns:
            list: The list of pairs of elemnts of target sum

        Raises:
            TypeError: If the target is not an integer or float
        
        """


        # Validate that the target is an integer or float

        if not isinstance(target,(int,float)):
            raise TypeError("target must be an int or float")

        # Validate that the input is a list

        if not isinstance(list1,list):
            raise TypeError("Input must be a list")


        # Logic

        pairs = []
        for i in range(len(list1)):
            for j in range(i+1,len(list1)):
                if list1[i] + list1[j] == target:
                    pairs.append((list1[i],list1[j]))

        return pairs

# Q38. Write a Python program to convert a list of tuples into a dictionary.
    
    def list_to_dict(self, list1: list) -> dict:


        """
        Function to convert list of tuples to a dictionary of key and value pairs.

        Args:
            list1(list): List of tuples

        Returns:
            dict: The dictaionary of converted list elements

        Raises:
            TypeError: If the input is not list of tuples
        
        """




        # Validate that the input is a list of tuples.

        for item in list1:
            if not isinstance(item,tuple):
                raise TypeError("Input must be a list of tuples")


        # Logic


        dict = {}
        for key,value in list1:
            dict[key] = value

        return dict


# Q39.


# Q40. Write a Python program to find the median of a list of numbers.

    def find_median(self, list1: list) -> int:
        """
        Calculates the median of the list of numbers

        Args:
            list1(list): The list of elements

        Returns:
            int: The median of the list

        """


        # Logic 


        list1.sort()
        mid = len(list1) // 2
        
        if len(list1) % 2 != 0:
            
            median = list1[mid]
            return median
        else:
            median = (list1[mid] + list1[mid-1]) / 2
            return median


# Q41. Write a Python program to sort a dictionary by its values.

    def sort_dict(self, fruits: dict) -> dict:

        """
        Sort a dictionary by its values

        Args:
            fruits(dict): The dictionary to be sorted

        Returns:
            dict: The sorted dictionary by values

        Raises:
            TypeError: If the input is not a dictionary

        """

        # Validate that the input is a dictionary

        if not isinstance(fruits,dict):
            raise TypeError("Input must be a dictionary")

        # Logic 
            
        return sorted(fruits.items(),key = lambda x: x[1])


# Q42. Write a Python program to calculate the LCM of two numbers.

    def lcm_finder(self, a: int, b: int) -> int:
        """
        Calculates the LCM of two numbers

        Args:
            a(int): The first number
            b(int): The second number
            
        Returns:
            int: The LCM of two numbers

        Raises:
            TypeError: If the inputs are not int
        
        """

        # Validate that the input is an integer

        if not isinstance(a,int) or not isinstance(b,int):
            raise TypeError("Input must be an integer")

        # Validate that the input is not 0

        if a == 0 or b == 0:
            raise ValueError("Input must be greater than 0")

        # Logic

        def gcd(a, b):
            while b  != 0:
                a, b = b, a % b

            return a

        return abs((a * b) // gcd(a, b))


# Q43. Write a Python program to convert a binary number to decimal.

    def binary_to_decimal(self, binary:str ) -> int:
        
        """
        Converts a binary number to decimal

        Args:
            binary(str): The Binary number 

        Returns:
            int: The Decimal conversion

        Raises:
            TypeError: If the number is not a str
            ValueError: If the number is not 0 or 1
        
        """


        # Validate that the input is a string

        if not isinstance(binary,str):
            raise TypeError("The input must be a str")

        # Validate that the input is 0 or 1

        for digit in binary:
            if digit != "0" and digit != "1":
                raise ValueError("The digits must be 0 or 1")

        # Logic

        total = 0
        power = 0

        for digit in reversed(binary):
            if digit == "1":

                total = total + 2**power
            power = power + 1

        return total


# Q 44. Write a Python program to swap two numbers without using a temporary variable.

    def swap_numbers(self, a: int, b: int) -> tuple[int, int]:
        """
        Swaps two variables without using an explicit temporary variable.

        Args:
            a (int): The first number.
            b (int): The second number.

        Returns:
            tuple[int, int]: The swapped numbers (b, a).
            
        """

        # Logic
        
        a, b = b, a
        return a, b

# Q45. Write a Python program to find the common elements in three lists.

    def find_common(self, list1: list, list2: list, list3: list) -> list:

        """
        Returns a list of elements common in three lists

        """

        # Logic

        common = []

        for item in list1:
            if item in list2 and item in list3 and item not in common:
                common.append(item)

        return common


# Q46. Write a Python program to remove the nth occurrence of a given character in a string.    

    def remove_char(self, string: str, char: str, n:int) -> str:

        """
        Removes the nth occurance of a character in a string

        Args:
            string(str): The input string
            char(str): The character to remove
            n(int): The occurance of character to remove
        
        Returns:
            str: The New string
        
        """

        # Logic


        occurance = 0
        result_char = []

        for current_char in string:
            if current_char == char:
                occurance = occurance + 1
                if occurance == n:
                    continue
                
            result_char.append(current_char)

        return "".join(result_char)

# Q47. Write a Python program to find the first non-repeated character in a string.


    def first_non_repeat(self, text:str) -> str:
    

        """
        Returns the first non-repeated character in a string

        Args:
            text(str): The input string

        Returns:
            str: The first non repeated char
        
        """


        # Logic

        char_count = {}
        for char in text:
            
            if char in char_count:
                char_count[char] += 1

            else:
                char_count[char] = 1

        for char in text:
            if char_count[char] == 1:

                return  char

# Q48. Write a Python program to check if a string contains only digits.

    def is_digit(self, string:str) -> bool:


        """
        Check whether a string contains only digit characters.

        Returns True for an empty string or a string of digits; otherwise,
        returns False.
        """


        for item in string:
            if item < "0" or item > "9":
                return False
        return True


# Q49. Write a Python program to check whether a number is an Armstrong number or not.

    def is_armstrong(self, num: str) -> bool:
        
        """
        Check whether a number is an Armstrong number.

        An Armstrong number is a number that is equal to the sum of its own digits raised to the power of the number of digits.

        Args:
            num (str): The input number as a string.
        """
        power = len(num)
        sum = 0
        for i in num:
            sum = sum + int(i)**power
        if str(sum) == num:
            return True
        else:
            return False

# Q50. Write a Python program to check whether a number is a perfect number or not. 




#------Main Execution-------

if __name__=="__main__":
    try:
        object = CustomClass()
        # print(object.reverse_string("python"))

        # print(object.largest_item([1,2,3,4,5,6,7,8,9]))

        # print(object.prime_no(7))

        # print(object.prime_numbers_between(100,200))

        # print(object.calculate_factorial(5))

        # print(object.is_palindrome("malayalam"))

        # print(object.find_vowel("Hello, World!"))

        # print(object.find_vowel("Python Programming"))

        # print(object.number_list([1,2,3,4,5,6,7,8,9]))

        # print(object.sum_digits(123))

        # print(object.remove_duplicate([1,2,3,4,5,6,7,8,9,1,2,3]))

        # print(object.factorial(5))

        # print(object.count_characters("Hello, World!"))

        # print(object.is_anagram("listen", "silent"))

        # print(object.fibonacci_series(10))

        # print(object.is_leapyear(2020))

        # print(object.num_power(2,3))

        # print(object.even_number(10))

        # print(object.binary_search([1,2,3,4,5,6,7,8,9], 5))

        # print(object.reverse_sentence("Hello World! This is a test sentence."))

        # print(object.gcd(48, 18))

        # print(object.gcd(0, 18))  
    
        # print(object.decimal_to_binary(10))

        # print(object.intersection_list([1, 2, 3, 4, 5], [4, 5, 6, 7, 8]))
        
        # print(object.normalise_whitespace("  Hello,   World!  "))

        # print(object.list_sum([1, 2, 3, 4, 5]))

        # print(object.sort_list([4,3,2,6,7,8,9]))

        #

        # print(object.sorted_list([1, 2, 3, 4, 5]))

        # print(object.count_word_occurrences("sample.txt"))

        # print(object.find_missing([1, 2, 3, 5, 6]))

        # print(object.square_sum(5))

        # print(object.reverse_integer(-12345))

        # stack = object.Stack()
        # stack.push(1)
        # stack.push(2)
        # stack.push(3)
        # print(stack)
        # stack.pop()
        # print(stack)
        # stack.peek()

        # print(object.find_longest_word("To be a good programmer is easy if you are consistent"))

        #

        #

        # print(object.find_pairs([1, 2, 3, 4, 5], 5))

        # print(object.list_to_dict([('a', 1), ('b', 2), ('c', 3)]))

        # print(object.find_median([1, 2, 3, 4, 5]))

        # print(object.sort_dict({'apple': 3, 'banana': 1, 'cherry': 2}))

        # print(object.lcm_finder(12, 18))

        # print(object.binary_to_decimal("1010"))

        # print(object.swap_numbers(5, 10))

        # print(object.find_common([1, 2, 3], [2, 3, 4], [3, 4, 5]))

        # print(object.remove_char("Hello, World!", "o", 2))

        # print(object.first_non_repeat("swiss"))

        # print(object.is_digit("12345"))

        # print(object.is_armstrong("153"))

    # Exception Handling

    except Exception as e:
        print(e)


