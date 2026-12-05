from collections import Counter

colors = "roygbv"
nColors = len(colors)

distance = {}
for i, c in enumerate(colors):
    distance[c] = {}
    distance[c][c] = nColors
    for j in range(1, nColors):
        pos = (i + j) % nColors
        distance[c][colors[pos]] = j

def bruteForce(program):
    # time complexity: len(program) * len(colors)
    dist = 0
    pos = 0
    for target in program:
        # > an instruction of r would cause it to travel a distance of 6 before it found the next red waypoint
        # i.e. we always need to proceed past the current waypoint
        pos = (pos + 1) % nColors
        dist += 1
        while colors[pos] != target:
            pos = (pos + 1) % nColors
            dist += 1
    return dist

def preCalc(program):
    # precompute distance between all pairs of colors
    # uses nColors ^ 2 time and space to set up
    # then lenProgram time to compute answer.
    ans = 0
    cur = "r"
    for target in program:
        ans += distance[cur][target]
        cur = target
    return ans

def part2(program):
    counts = Counter(program)
    # the order to visit colors to maximize distance.
    farthestColors = "rvbgyo"
    optimizedProgram = ""
    for color in farthestColors:
        optimizedProgram += counts[color] * color
    print(optimizedProgram)
    return preCalc(optimizedProgram)


program = input()
print(bruteForce(program))
print(preCalc(program))
print(part2(program))
