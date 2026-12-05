import re

sampleInput = "[9] [*9] [/2] [1->9] [oct] [bksp]"

# 9 buttons. 9 ^ 3 = 729 possible combinations of 3 button presses.
input = "[6] [bksp] [*8] [9] [1->9] [0->4] [/3] [*9] [oct]"

def oct():
    def f(x):
        y = 0
        exp = 0
        while x > 0:
            y += (x % 8) * (10 ** exp)
            x //= 8
            exp += 1
        return y
    return f

assert oct()(0) == 0
assert oct()(123) == 173
assert oct()(173) == 255

def bksp():
    return lambda x: x // 10

def appendDigit(digit):
    return lambda x: 10 * x + digit

def multiply(y):
    return lambda x: x * y

def divide(y):
    return lambda x: x // y

def replace(a, b):
    return lambda x: int(str(x).replace(str(a), str(b)))

buttonPatterns = {
    r"^([0-9])$": appendDigit,
    r"^\*([0-9])": multiply,
    r"^\/([0-9])": divide,
    r"^([0-9])->([0-9])$": replace,
    r"^oct$" : oct,
    r"^bksp$": bksp,
}

def parseToken(token):
    for pattern, fn in buttonPatterns.items():
        regex = re.compile(pattern)
        match = regex.search(token)
        if match:
            args = [int(cap) for cap in match.groups()]
            return fn(*args)
    raise ValueError(f"invalid button {token}")

def parseInput(input):
    tokens = [token[1:-1] for token in input.split(" ")]
    return [parseToken(token) for token in tokens]

def part1(input):
    buttons = parseInput(input)
    vals = [0]
    ans = 0
    seen = {0}
    maxButtonPresses = 3
    for _ in range(maxButtonPresses):
        newVals = []
        for button in buttons:
            for val in vals:
                newVal = button(val)
                if newVal not in seen:
                    print(newVal)
                    seen.add(newVal)
                    ans += newVal
                    newVals.append(newVal)
        vals = newVals
    return ans

def part2(input):
    buttons = parseInput(input)
    vals = [0]
    ans = 0
    seen = {0}
    while vals:
        newVals = []
        for button in buttons:
            for val in vals:
                newVal = button(val)
                if newVal < 10000 and newVal not in seen:
                    print(newVal)
                    seen.add(newVal)
                    ans += newVal
                    newVals.append(newVal)
        vals = newVals
    return ans

# print(part2(sampleInput))
print(part2(input))
