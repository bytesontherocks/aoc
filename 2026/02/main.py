
def calculate_ex(input_file_name):
    instruction = open(input_file_name, "r").read()

    d = {'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}

    total_dist = 0
    last_char_val = 0
    
    for character in enumerate(instruction):
        current_char_val= d[character[1]]
        offset = current_char_val - last_char_val
        if offset <=0:
            offset+=6
        total_dist += offset
        last_char_val=current_char_val
        print(f"d: {current_char_val}, o: {offset}")

    print(f"ex1: {total_dist}")

    groups=[]
    groups.append("".join(char for char in instruction if char == 'r'))
    for k in reversed(list(d.keys())[1:]):
        groups.append("".join(char for char in instruction if char == k))


    total_dist_ex2 = 0
    last_char = 'r'
    
    for g in groups:
        print(g)
        if len(g) != 0:
            current_char_val= d[g[0]]
            offset = current_char_val - d[last_char]
            if offset <=0: offset+=6
            total_dist_ex2 += ((len(g)-1)*6) + offset
            last_char = g[0]
            print(f"ch: {g[0]}, ch_val: {current_char_val}, o: {offset}, len: {len(g)}, dist: {total_dist}")

    print(f"ex2: {total_dist_ex2}")




if __name__ == "__main__":
    calculate_ex("input.txt")