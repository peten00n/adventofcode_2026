# we have a repeating sequence : seq=['r','o','y','g','b','v']
# we have a random list of items in the sequence, that we need to work out the total distance of each step. 
# the distance is the number of indexes ahead of the last item, assuming the sequence repeats if the end is reached

 
seq=['r','o','y','g','b','v']

def choo_choo(input_string):
    journey=list(input_string)
    #start point is index[0] - 'r' 
    station='r'
    distance=0
    for stop in journey:
        seq_distance = seq.index(stop) - seq.index(station)
        if seq_distance > 0:
            add_distance=seq_distance
            #print(f'adding {add_distance}- {station} to {stop}')
        if seq_distance <= 0:
            add_distance=(6+seq_distance)
            #print(f'adding {add_distance} - {station} to {stop}')
        distance+=add_distance
        #reset current position to new station
        station = stop
    print(f'total distance: {distance}')

def rearrange_input(input_string):
    #rearrange the input string to be in the order of highest distance from the last item in the sequence, so that the total distance is maximized.
    #get distinct chars in input
    #r's always go first
    best_distance_seq = ['r','v','b','g','y','o']
    rearranged_input = ''
    for chr in best_distance_seq:
        if chr in input_string:
            rearranged_input += chr * input_string.count(chr)
    if len(rearranged_input) != len(input_string):
        print('warning: rearranged input is not the same length as original input')
    for char in seq:
        if input_string.count(char) != rearranged_input.count(char):
            print(f'warning: {char} count is not the same in rearranged input')
    #print(rearranged_input)
    return rearranged_input


with open("day2_input.txt") as file:
    input_string = file.read()
print('total distance from source input:')
choo_choo(input_string)
print('total distance from rearranged input:')
choo_choo(rearrange_input(input_string))
