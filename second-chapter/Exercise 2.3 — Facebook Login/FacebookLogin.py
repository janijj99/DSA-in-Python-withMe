users = ["Adit", "Bhavin", "Chirag", "Deep", "Zakhir"]

target = "Chirag"

low = 0
high = len(users) - 1

while low <= high:
    mid = (low + high) // 2

    if users[mid] == target:
        print("Login Found!")
        break

    elif users[mid] < target:
        low = mid + 1

    else:
        high = mid - 1