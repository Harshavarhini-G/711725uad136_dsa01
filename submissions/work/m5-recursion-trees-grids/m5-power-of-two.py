def is_power_of_two(n):
    if n == 1:
        return True                      # 2 to the power 0
    if n <= 0 or n % 2 == 1:
        return False
    return is_power_of_two(n // 2)


print(is_power_of_two(1))
print(is_power_of_two(16))
print(is_power_of_two(3))
