def is_valid(s):
    pairs = {")": "(", "]": "[", "}": "{"}
    stack = []
    for ch in s:
        if ch in pairs:                       # a closing bracket
            if not stack or stack.pop() != pairs[ch]:
                return False
        else:                                 # an opening bracket
            stack.append(ch)
    return len(stack) == 0                    # nothing left open


for s in ["()", "()[]{}", "(]", "([)]", "{[]}"]:
    print(is_valid(s))
