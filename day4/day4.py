'''
we have strings like: 

rgbrgbrgbr
?rv
o??v???y
??bg?v??
??b?????
???

have to figure out the shortest set of characters (input) which when repeated would match the string even with extra tail characters. 

the first string can be produced by 'rgb' since when repeated it would produce 'rgbrgbrgbr...' which includes the input.

?'s are any character, but it makes total sense it would be a character that exists in the string.
so the last 2 strings would be satisfied by 'b' and any single character  respectively.

?rv could be any character +rv but the shortest would be 'vr' since when repeated it would produce 'vrvrvr...' which includes the input 

o??v???y requires a minimum of five instructions (characters) to reproduce, such as ovyvo. These would produce ovyvoovy.
??bg?v?? requires a minimum of four instructions; one way to do this is with bvbg, producing bvbgbvbg


'''


def shortest_pattern(text):

    for pattern_length in range(1, len(text) + 1):
        pattern = [None] * pattern_length
        valid = True

        for index, char in enumerate(text):
            if char == "?":
                continue

            slot = index % pattern_length
            if pattern[slot] is not None and pattern[slot] != char:
                valid = False
                break

            pattern[slot] = char

        if valid:
            # using 'o' as default unknown char
            template = "".join(
                "o" if char is None else char
                for char in pattern
            )
            return pattern_length, template

test_cases = ["rgbrgbrgbr", "?rv", "o??v???y", "??bg?v??", "???", "??b?????"]

with open("day4_input.txt") as file:
    test_cases = []
    for line in file:
        line = line.strip()
        test_cases.append(line)

total_length = 0
for string in test_cases:
    length, pattern = shortest_pattern(string)
    total_length += length
    # print(f"Input: {string}, Shortest Pattern Length: {length}, Pattern: {pattern}")

print(f"total length: {total_length}")