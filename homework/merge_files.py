MAX_INT = 2000000000


def merge_files(a: str, b: str, result: str):
    fa = open(a, "r")  # "r" = open for reading
    fb = open(b, "r")
    fr = open(result, "w")  # "w" = open for writing

    line1 = fa.readline()  # readline() => None
    line2 = fb.readline()

    while line1 or line2:
        if line1:  # Because '', None, 0 - all evaluate to False
            num_a = int(line1)
        else:
            num_a = MAX_INT

        num_b = int(line2) if line2 else MAX_INT

        if num_a < num_b:
            fr.write(line1)
            line1 = fa.readline()
        else:
            fr.write(line2)
            line2 = fb.readline()

    fr.close()
    fb.close()
    fa.close()


# m1 = [1, 3, 6, 7, 13, 16]
# #               ^
# m2 = [2, 7, 8, 9, 10]
# #           ^

# res = [1, 2, 3, 7]

merge_files("homework/input1.txt",
            "homework/input2.txt", "homework/result.txt")
