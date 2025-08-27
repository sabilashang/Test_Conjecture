def loop(k, file):
    while k != 1:
        file.write(f"{int(k)} ")
        if k % 2 == 0:
            k = k / 2
        else:
            k = 3*k + 1
    file.write("1\n")


with open("collatz_sequences1.txt", "a+") as file:
    n = 1
    while True:
        loop(n, file)
        file.write("\n")
        n += 1
