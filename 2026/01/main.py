
def calculate_ex(input_file_name):
    f = open(input_file_name, "r")
    lines = f.readlines()
    d = {}
    for line in lines:
        l = int(line)
        try:
            d[l] += 1
        except KeyError:
            d[l] = 1

    #d_sorted = dict(sorted(d.items(), key = lambda item : item[1], reverse = True)) # max to min
    d_sorted = dict(sorted(d.items(), key = lambda item : item[1])) # min to max
    res = 1
    count = 3
    for k in d_sorted.keys():
        if count > 0:
            res *= k
            print(res)
            count -= 1
        else: 
            break

    print(res)





if __name__ == "__main__":
    calculate_ex("input.txt")