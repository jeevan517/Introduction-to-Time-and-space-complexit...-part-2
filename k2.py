def linear_starch(arr, target):
    steps = 0
    for i in range(len(arr)):
        steps += 1
        if arr[i] == target:
            print("Found after", steps,"steps")
            return
    print("Not found after", steps, "steps")


arr = [10, 20, 30, 40, 50]

linear_starch(arr, 10)  # Best case
linear_starch(arr, 50)  # average case
linear_starch(arr, 99)  # Worst case
