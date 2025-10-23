def solution(arr, N, M):
    sums = []
    # Tính tổng cho từng nhóm M phần tử liên tiếp
    for i in range(N - M + 1):
        s = sum(arr[i:i + M])
        sums.append(s)
    # Trả về hiệu giữa tổng lớn nhất và nhỏ nhất
    return max(sums) - min(sums)
