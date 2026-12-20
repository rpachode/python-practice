if __name__ == '__main__':
    n = int(input())
    arr = map(int, input().split())
    new = set(arr)
    sorted_arr = sorted(new)

print(sorted_arr[-2])
