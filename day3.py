import sys

m = [line.strip() for line in sys.stdin]

def check(i, j):
    return i >= 0 and i < len(m) and j >= 0 and j < len(m) and m[i][j] == "#"

def part1():
    squares = 0
    for i, row in enumerate(m):
        for j, col in enumerate(row):
            if col != "#":
                continue
            for k in range(1, len(m)):
                if check(i+k, j) and check(i, j+k) and check(i+k, j+k):
                    squares += 1
    return squares

def part2():
    # new approach: check every pair of trees and see if they form the top of a square
    trees = []
    for i, row in enumerate(m):
        for j, col in enumerate(row):
            if col == "#":
                trees.append((i, j))

    squares = 0
    for p, tree1 in enumerate(trees):
        for tree2 in trees[p+1:]:
            r1, c1 = tree1
            r2, c2 = tree2
            if r2 < r1 or c2 <= c1:
                continue
            dr = r2 - r1
            dc = c2 - c1
            r3, c3 = r1 + dc, c1 - dr
            r4, c4 = r2 + dc, c2 - dr
            if check(r3, c3) and check(r4, c4):
                squares += 1
    return squares

print(part2())
