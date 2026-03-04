is_continue = True

while is_continue:
    print("1 - The sum of the elements\n"
          "2 - Vowels and consonants\n"
          "3 - The N number\n"
          "4 - Perfect numbers up to N\n"
          "5 - Is N the Armstrong number\n"
          "6 - N (if odd and even)\n"
          "7 - exit\n")
    user_choice = input("Enter action number: ")
    if user_choice == '1':
        from random import randint

        rows_number = int(input("Enter rows number: "))
        columns_number = int(input("Enter columns number: "))

        matrix = []

        for r_num in range(0, rows_number):
            empty_row = []
            matrix.append(empty_row)
            for c_num in range(0, columns_number):
                elem = randint(0, 100)
                matrix[r_num].append(elem)
            print(matrix[r_num])

        summa = 0

        for r_num in range(0, rows_number):
            for c_num in range(0, columns_number):
                if r_num + c_num == columns_number - 1:
                    summa += matrix[r_num][c_num]

        print(f"Sum of secondary diagonal is: {summa}")

    elif user_choice == '2':
        text = input("Enter your string: ")

        vowel_count = 0
        consonant_count = 0

        for ch in text.lower():
            if ch.isalpha():
                if ch in "aeiouy":
                    vowel_count += 1
                else:
                    consonant_count += 1

        print(f"The number of vowels is: {vowel_count}")
        print(f"The number of consonants is: {consonant_count}")

    elif user_choice == '3':


        def is_prime(N):
            if N < 2:
                return False
            for i in range(2, int(N ** 0.5) + 1):
                if N % i == 0:
                    return False
            return True


        N = int(input("Enter your number: "))
        print(f"{N} {'is' if is_prime(N) else 'is not'} a prime number")

    elif user_choice == '4':

        N = int(input("Enter your number: "))

        print(f"Perfect numbers before {N}:")

        for num in range(2, N + 1):
            divisors_sum = 0
            for i in range(1, num):
                if num % i == 0:
                    divisors_sum += i
            if divisors_sum == num:
                print(num)

    elif user_choice == '5':

        N = int(input("Enter your number: "))
        original = N

        num_digits = len(str(N))
        sum_of_powers = sum(int(digit) ** num_digits for digit in str(N))

        if sum_of_powers == original:
            print(f"{N} is an Armstrong number")
        else:
            print(f"{N} isn't an Armstrong number")

    elif user_choice == '6':

        N = int(input("Enter your number: "))

        steps = 0
        current = N

        while current != 1:
            if current % 2 == 0:
                current = current // 2
            else:
                current = current * 3 + 1
            steps += 1

        print(f"{N} will turn into 1 in {steps} steps")

    elif user_choice == '7':
        is_continue = False
    else:
        print("No such action!")

    print("=" * 50)