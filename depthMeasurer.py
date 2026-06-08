def depth_measurer(line):
    i = 0
    while i < len(line) and line[i] == ' ':
        i += 1
    
    return i // 3                #depth depends on the number of leading spaces, 3 spaces = 1 level 