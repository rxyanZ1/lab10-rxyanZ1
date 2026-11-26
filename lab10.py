# Problem-solving practice 2 (competition / LeetCode style) - a step up in difficulty.
#
# Most of these are natural fits for a STACK or a QUEUE (this week's data structures).
#
# For EACH problem, work out your problem-solving OUTLINE first - restate the problem,
# try a small example by hand, and sketch your approach - BEFORE you write or generate
# any code. You may use an AI assistant to help implement your plan (see the README),
# but do the thinking first.
#
# Do not rename the functions - the tests use these names.


def eval_rpn(tokens): # DONE test passed
    # Outline (write your plan here first):

    # function should iterate over the array storing integers in a stack until an operand is reached
    # once an operand is reached, pop 2 of the integers and apply the operand
    # after completion push the number(truncated) back onto the stack
    # continue the loop (while loop?)

    #   ...
    # TODO: `tokens` is a list of strings in Reverse Polish Notation - either an integer
    #   or one of the operators "+", "-", "*", "/". Evaluate it and return the integer
    #   result. Division should truncate toward zero (int(a / b)).
    #   Example: ["2","1","+","3","*"]  ->  9
    
    stack = []

    for elem in tokens :
        if elem not in ["+", "-", "*", "/"]:
            stack.append(int(elem))
        else:
            temp1 = stack.pop()
            temp2 = stack.pop()
            # (int) typecasting auto truncates
            if (elem == "+"):
                current_ans = int(temp1 + temp2)
                stack.append(current_ans)
            elif (elem == "-"):
                current_ans = int(temp2 - temp1)
                stack.append(current_ans)
            elif (elem == "*"):
                current_ans = int(temp1 * temp2)
                stack.append(current_ans)
            elif (elem == "/"):
                current_ans = int(temp2 / temp1)
                stack.append(current_ans)
        
    return current_ans


def decode_string(s): # DONE test passed
    # Outline:

    # read the string one element at a time, use a stack to keep track of current number and string
    # once a '[' is reached save the current string and number to the stack, then reset both temp variables
    # once a ']' is reached pop the previous string and number from the stack, attach them as 
    # previous string + (current string * repeat number) then add that result to the current string

    #   ...
    # TODO: decode a string written with the rule k[encoded], meaning `encoded` repeated
    #   k times. The brackets can be nested.
    #   Example: "3[a2[c]]"  ->  "accaccacc"

    current_str = ""
    current_num = 0
    stack = []

    for elem in s:
        if elem.isdigit():
            current_num = current_num * 10 + int(elem)
        elif elem == "[":
            stack.append((current_str, current_num))
            current_str = ""
            current_num = 0
        elif elem == "]":
            previous_str, num = stack.pop()
            current_str = previous_str + (current_str * num)
        else:
            current_str += elem

    return current_str


def daily_temperatures(temps):
    # Outline:

    # function should go over each array element checking if the next element is greater than the previous one
    # while the previous element isn't greater than the last keep a count of how many elements passed that are less
    # once an element is greater, push that value to an array and reset the counter

    #   ...
    # TODO: for each day, return how many days you'd wait for a WARMER temperature.
    #   Put 0 if no warmer day ever comes.
    #   Example: [73,74,75,71,69,72,76,73]  ->  [1,1,4,2,1,1,0,0]
    
    day_count = [0] * len(temps)
    stack = []

    current_temp = temps[0]
    count = 0

    for i in range(len(temps)):
        while stack and temps[i] > temps[stack[-1]]:
            previous_i = stack.pop()
            day_count[previous_i] = i - previous_i
        stack.append(i)

    return day_count



def num_islands(grid):   # Part 4 - stretch (optional)
    # Outline:
    #   ...
    # TODO: `grid` is a list of equal-length strings of "1" (land) and "0" (water).
    #   Count the islands - groups of "1"s connected up/down/left/right (not diagonally).
    #   Example: ["11000","11000","00100","00011"]  ->  3
    pass


def main():
    # Optional scratch space - try your functions here, then run: python lab10.py
    # print(eval_rpn(["2", "1", "+", "3", "*"]))   # 9
    pass


if __name__ == "__main__":
    main()
