#bội chung nhỏ nhất của hai số
from math import *
a, b = 3, 6
print(lcm(a, b))
#sqrt
print(sqrt(36))
#isqrt : interger square root
print(isqrt(39))
print(isqrt(14))
#pow : power
print(pow(2, 10))
print(pow(10, 1/3))
print(pow(27, 1/3))
#ceil : làm tròn lên 
print(ceil(2.2))
#floor : làm tròn xuống
print(floor(2.2))
#factorial
print(factorial(5))
#gcd : greatest common divisor
print(gcd(2,3))
#comb(n, k) : combine tính tổ hợp chập k của n
print(comb(10, 2))
#perm(n, k=none)
print(perm(5, 3))
#abs min max sum len
# Giá gốc và thuế
gia_goc = 123.456
vat = 0.08

# Tính tổng tiền sau thuế
tong_tien = round(gia_goc * (1 + vat), 2)  # Làm tròn để tính toán

# Hiển thị hóa đơn đẹp mắt
print("🧾 HÓA ĐƠN MUA HÀNG")
print(f"Giá gốc:       {gia_goc:.2f} đồng")
print(f"Thuế VAT (8%): {gia_goc * vat:.2f} đồng")
print(f"Tổng cộng:     {tong_tien:.2f} đồng")

#in bảng cửu chương từ 1 đến 10
for i in range(1,11):
    for j in range(1,11):
        print(f"{j} * {i:2} = {i * j:3}", end = "|\t")
    print()
print()
def isPrime(n):
    for i in range(2, int(n ** (0.5) + 1)):
        if n % i == 0:
            return False
        else:
            return True
n = 6
print(isPrime(n))
print()
n = 24
ans = 0
i = 2
while i <= n: # khi i nhỏ hon bằng n thì vòng lặp thực hiện
    while n % i == 0: #vòng lặp điều kiện nhỏ hơn là điều kiện khi n chia hết cho i
        ans += i #biến ans cộng với giá trị i khi điều kiện trên thỏa mãn
        n //= i #n thay dổi giá trị là lấy phần nguyên của n cho i và vòng lặp tiếp tục
    i += 1 #kiểm tra xong một số thì i tăng lên một giá trị
    print(ans)
k = 4
for i in range(k):
    print(" " * (k-i) + "*" * (2*i + 1))
print()
var = 24
ans = 0
for i in range(2,var):
    if var % i == 0:
        ans += i
        var //= i
        i -= 1
        print(ans)
print()
def factorSum(m):
    ans = 0
    for i in range(2,m):
        if m % i == 0:
            ans += i
            m //= i
    
    return 
print(factorSum(24))
print()


