def counting_sort(arr):
    if len(arr) == 0:
        return arr

    count = [0] * (max(arr) + 1)

    for num in arr:
        count[num] += 1

    result = []

    for i in range(len(count)):
        for j in range(count[i]):
            result.append(i)

    return result


data = [4, 2, 2, 8, 3, 3, 1, 0, 4, 0]

print(counting_sort(data))