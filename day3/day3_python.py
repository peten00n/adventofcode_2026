'''
we have to find 'square' shapped patterns of '#' chars in a block like this
there are 2 squares here

#...#..
.......
..#...#
.......
#...#..
.......
..#...#

read the block in as a list of just the 'postions' with trees (#)
eg '#...#..' becomes [0,4] (the indexes of the # chars)
to match a square pattern, we need to find 4 positions that are the same distance apart across and down
this square's coordinates are (0,0),(4,4) 
the block could a list of lists eg: 

forest = [[0,4],[],[2,6],[],[0,4],[],[2,6]]

it has to work if there are more than 2 trees in a row, there are 5 squares in this block, 
one large and 4 small ones 

#.#.# [0,2,4]
..... []
#.#.# [0,2,4]
..... []
#.#.# [0,2,4]

forest = [[0,2,4],[],[0,2,4],[],[0,2,4]]

squares at (0,0),(2,2) and (0,2),(2,4) and (2,0),(4,2) and (2,2),(4,4) 
and big square at (0,0),(4,4) 

Need to read a file in line by line to make the forest list of lists, 
then iterate through the forest to find all squares and return the count of squares found.
'''

#forest = [[0,2,4],[],[0,2,4],[],[0,2,4]]


with open("day3_input.txt") as file:
    forest = []
    for line in file:
        line = line.strip()
        row = []
        for i in range(len(line)):
            if line[i] == '#':
                row.append(i)
        forest.append(row)

squares= [] 
#iterate through forest indexed lists based on iter to len(forest) -2 to acount for 0 index 
# and not processing last row, can't have a square starting there
for row in range(len(forest)-2):
    #iterate through the positions in the row, there may be different numbers of trees in each row 
    # and we need to analyse all potential squares. 
    trees_in_row = len(forest[row])
    tree_pos = 0
    for tree in forest[row]:
        if tree_pos + 1 < trees_in_row:
            next_tree_pos = tree_pos + 1
            while next_tree_pos < trees_in_row:
                next_tree = forest[row][next_tree_pos]
                tree_distance = next_tree - tree
                # is there a match pair of trees in the row which is distance rows below? 
                if row + tree_distance < len(forest) and tree in forest[row + tree_distance] and next_tree in forest[row + tree_distance]:
                    print(f'square found at: ({row},{tree}),({row + tree_distance},{next_tree})')
                    squares.append(((row, tree), (row + tree_distance, next_tree)))
                next_tree_pos += 1
        tree_pos += 1

print(f'squares found: {len(squares)}')


'''
Now we have to find rotated squares, these both contain rotate squares: 

.#...
....#
.....
#....
...#.

identifed by having the same distance between the trees in both rows and columns, but the trees are not in the same column
eg, tree 2 is 1 row down and 3 columns right of tree 1, tree 3 is still 3 rows down from tree 1, tree 4 is 3 rows down from tree 1 
crucially tree3 is 1 column behind tree 1, and tree 2 is 1 row below tree 1 - this offset is always true for rotated squares


..#..
.....
#...#
.....
..#..

same rules work for the second example - tree 2 is 2 rows down and 2 columns right from tree 1
tree 3 is 2 columns left and 2 rows down - same as the column and row offsets are reveresed
tree3(column) = tree1(column) - (tree2(row) - tree1(row))
tree3(row) = tree1(row) + (tree2(column) - tree1(column))
tree4(column) = tree2(column) - (tree2(row) - tree1(row))
tree4(row) = tree2(row) + (tree2(column) - tree1(column))

so we need to check for each 'tree' (tree1) in all but the last column and row - compare to each other tree (tree2)
which must be below and to the right (tree2(row) > tree1(row) and tree2(column) > tree1(column))


this one contains 6 squares
..#....
....#..
.#....#
...#...
#....#.
..#....
....#..

forest=[[2],[4],[1,6],[3],[0,5],[2],[4]]

this one also contains 6 squares
#..#..#
.......
.......
#..#..#
.......
.......
#..#..#

forest=[[0,3,6],[],[],[0,3,6],[],[],[0,3,6]]
'''


rotated_squares = []

# similar logic to get each tree
for row in range(len(forest)-2):
    trees_in_row = len(forest[row])
    tree_pos = 0
    for tree in forest[row]:
        # a tree is now a column, row couple
        tree1=(row, tree)
        #print(f'checking tree1: {tree1}')
       
        forest_rows = range(row, len(forest)-2)
        
        for row2 in forest_rows:
            next_tree_pos = tree_pos + 1 if row2 == row else 0
            trees_in_row2 = len(forest[row2]) - tree_pos if row2 == row else len(forest[row2])
            
            while next_tree_pos < trees_in_row2:
                tree2 = (row2, forest[row2][next_tree_pos])
                #print(f'checking tree2: {tree2}')
                if (tree2[0] > tree1[0] and tree2[1] > tree1[1]):
                    #calculate the offsets
                    row_offset = tree2[0] - tree1[0]
                    col_offset = tree2[1] - tree1[1]
                    #calculate the positions of the other 2 trees
                    tree3 = (tree1[0] + col_offset, tree1[1] - row_offset)
                    tree4 = (tree2[0] + col_offset, tree2[1] - row_offset)
                    
                    if (tree3[0] < len(forest) and 
                        tree4[0] < len(forest) and 
                        tree3[1] in forest[tree3[0]] and 
                        tree4[1] in forest[tree4[0]]):
                        #print(f'rotated square found at: {tree1},{tree2},{tree3},{tree4}')
                        rotated_squares.append((tree1,tree2,tree3,tree4))
                next_tree_pos += 1
    tree_pos += 1
print(f'rotated squares found: {len(rotated_squares)}')

print(f'total squares found: {len(squares) + len(rotated_squares)}')

