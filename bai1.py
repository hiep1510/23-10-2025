def solution(arr, N, M):
    # Sắp xếp mảng bằng Selection Sort
    for i in range(N - 1):
        min_idx = i
        for j in range(i + 1, N):
            if arr[j] < arr[min_idx]:
                min_idx = j
        arr[i], arr[min_idx] = arr[min_idx], arr[i]

    # Tính tổng phần tử có chỉ số là bội số của M (trừ 0)
    total = 0
    for i in range(1, N):
        if i % M == 0:
            total += arr[i]
    return total


# --- Phần nhập dữ liệu ---
N = int(input("Nhập số lượng phần tử N: "))
M = int(input("Nhập giá trị M: "))
arr = list(map(int, input(f"Nhập {N} số tự nhiên, cách nhau bởi khoảng trắng: ").split()))

# --- Gọi hàm và in kết quả ---
result = solution(arr, N, M)
print("Kết quả:", result)
