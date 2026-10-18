eggs = 2
floors = 10

# dp[e][f] is the minimum number of tries for e eggs and f floors.
dp = [[0 for _ in range(floors + 1)] for _ in range(eggs + 1)]

for f in range(1, floors + 1):
    dp[1][f] = f

for e in range(2, eggs + 1):
    for f in range(1, floors + 1):
        dp[e][f] = f

        for x in range(1, f + 1):
            tries = 1 + max(dp[e - 1][x - 1], dp[e][f - x])
            if tries < dp[e][f]:
                dp[e][f] = tries

print("Minimum number of tries:", dp[eggs][floors])
