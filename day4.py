import sys


# runtime complexity: O(N^2)
def minInstructions(barcode):
    def check(barcode, k):
        instructions = k * ["?"]
        for i, c in enumerate(barcode):
            if c == "?":
                continue
            if instructions[i % k] != "?" and instructions[i % k] != c:
                return False
            instructions[i % k] = c
            i += 1
        return True

    for nInstructions in range(1, len(barcode)):
        if check(barcode, nInstructions):
            return nInstructions
    return len(barcode)

def part1():
    totalInstructions = 0
    for line in sys.stdin:
        barcode = line.strip()
        mi = minInstructions(barcode)
        totalInstructions += mi
        print(barcode, mi)
    print(totalInstructions)

def part2():
    barcode = ""
    for line in sys.stdin:
        barcode += line.strip()
    # print(barcode)
    print(minInstructions(barcode))

part2()
