import os

def exo_1_1():
    current_number = 50
    counter = 0

    with open("input_exo_1.txt", "r") as file:
        for line in file:
            line = line.strip()       
            direction = line[0]       
            number = int(line[1:])       

            if direction == 'R':
                current_number += number
            elif direction == 'L':
                current_number -= number

            else:
                raise ValueError("Invalid direction")

            current_number %= 100

            if current_number == 0:
                counter += 1

    print("solution exo 1_1 :", counter)


def exo_1_2():
    starting_number = 50
    counter = 0


    with open("input_exo_1.txt", "r") as file:

        for line in file:
            line = line.strip()
            dir = line[0]
            val = int(line[1:])

            if dir not in ("L", "R"):
                raise ValueError("Invalid direction")

            v, r = divmod(val, 100)
            counter += v

            delta = -r if dir == "L" else r
            p = starting_number + delta

            if starting_number != 0:
                if p<=0 and dir == "L":
                    counter += 1
                elif p>=100 and dir == "R":
                    counter += 1

            starting_number = p % 100
        

    print(f"solution exo1_2: {counter}")


def exo_2_1():
    result = 0
    with open("input_exo_2.txt", "r") as file:
        content = file.read().strip()
        ranges_str = content.split(",")

        for r in ranges_str:
            start, end = r.split("-")

            for n in range(int(start), int(end) + 1):
            
                n = int(n)
                s = str(n)
                l = len(s)

                if l % 2 == 0:
                    first_half = s[:l // 2]
                    second_half = s[l // 2:]

                    if first_half == second_half:
                        #print(n)
                        result += n

    print("solution exo 2.1 :", result)

def exo_2_2():  
    result = 0
    with open("input_exo_2.txt", "r") as file:
        content = file.read().strip()
        ranges_str = content.split(",")

        for r in ranges_str:
            start, end = map(int, r.split("-"))

            for n in range(start, end + 1):
                s = str(n)
                l = len(s)

                for k in range(1, l // 2 + 1):
                    if l % k != 0:
                        continue

                    pattern = s[:k]
                    repetitions = l // k

                    if pattern * repetitions == s:
                        #print(n)
                        result += n
                        break  
    print("solution exo 2.2 :", result)

def exo_3_1():
    result = 0

    with open("input_exo_3.txt", "r") as file:
        for line in file:
            digits = [int(c) for c in line.strip()]

            max_first = digits[0]
            max_joltage = 0

            for d in digits[1:]:
                # calcul du joltage avec le meilleur premier chiffre possible
                max_joltage = max(max_joltage, 10 * max_first + d)

                # mise à jour du meilleur premier chiffre
                max_first = max(max_first, d)

            result += max_joltage

    print("solution exo 3.1 :", result)

def exo_3_2():
    result = 0

    with open("input_exo_3.txt", "r") as file:
        for line in file:

            line = line.strip()
            digits = []
            for c in line:
                digits.append(int(c))

            length = len(digits)
            needed = 12
            to_remove = length - needed

            stack = []

            for i in range(len(digits)):
                current_digit = digits[i]

                # tant qu'on peut améliorer le nombre
                while True:
                    if len(stack) == 0:
                        break
                    if to_remove <= 0:
                        break
                    last_digit = stack[-1]
                    if last_digit < current_digit:
                        stack.pop()
                        to_remove -= 1
                    else:
                        break

                stack.append(current_digit)

            # construire le nombre final avec les 12 premiers chiffres
            final_digits = []
            for i in range(needed):
                final_digits.append(str(stack[i]))

            number_str = ""
            for d in final_digits:
                number_str += d

            number = int(number_str)
            result += number

    print("solution exo 3.2 :", result)

def exo_4_1():
    grid = []

    with open("input_exo_4.txt", "r") as file:
        for line in file:
            grid.append(line.strip())

    rows = len(grid)
    cols = len(grid[0])

    new_grid = []

    top_bottom_line = ""
    for _ in range(cols + 2):
        top_bottom_line += "."
    new_grid.append(top_bottom_line)

    for i in range(rows):
        new_line = "."
        new_line += grid[i]
        new_line += "."
        new_grid.append(new_line)

    new_grid.append(top_bottom_line)

    result = 0

    for i in range(1, rows + 1):
        for j in range(1, cols + 1):

            if new_grid[i][j] != "@":
                continue

            count = 0

            if new_grid[i-1][j-1] == "@":
                count += 1
            if new_grid[i-1][j] == "@":
                count += 1
            if new_grid[i-1][j+1] == "@":
                count +=  1

            if new_grid[i][j-1] == "@":
                count += 1
            if new_grid[i][j+1] == "@":
                count += 1

            if new_grid[i+1][j-1] == "@":
                count += 1
            if new_grid[i+1][j] == "@":
                count += 1
            if new_grid[i+1][j+1] == "@":
                count += 1

            if count < 4:
                result += 1

    print("solution exo 4_1 :", result)

def exo_4_2():
    grid = []
    with open("input_exo_4.txt", "r") as file:
        for line in file:
            grid.append(line.strip())
    rows = len(grid)
    cols = len(grid[0])
    new_grid = []
    top_bottom_line = []
    for _ in range(cols + 2):
        top_bottom_line.append(".")
    new_grid.append(top_bottom_line)
    for i in range(rows):
        new_line = ["."]
        for char in grid[i]:
            new_line.append(char)
        new_line.append(".")
        new_grid.append(new_line)
    new_grid.append(top_bottom_line[:])  # Copie de la ligne
    result = 0
    condition = True
    while condition:
        new_counter = 0
        for i in range(1, rows + 1):
            for j in range(1, cols + 1):
                if new_grid[i][j] != "@":
                    continue
                count = 0
                if new_grid[i-1][j-1] == "@":
                    count += 1
                if new_grid[i-1][j] == "@":
                    count += 1
                if new_grid[i-1][j+1] == "@":
                    count += 1
                if new_grid[i][j-1] == "@":
                    count += 1
                if new_grid[i][j+1] == "@":
                    count += 1
                if new_grid[i+1][j-1] == "@":
                    count += 1
                if new_grid[i+1][j] == "@":
                    count += 1
                if new_grid[i+1][j+1] == "@":
                    count += 1
                if count < 4:
                    result += 1
                    new_counter += 1
                    new_grid[i][j] = "."
        if new_counter == 0:
            condition = False
    print("solution exo 4_2 :", result)

    










if __name__ == "__main__":
    exo_1_1()
    exo_1_2()
    exo_2_1()
    exo_2_2()
    exo_3_1()
    exo_3_2()
    exo_4_1()
    exo_4_2()

        


        
