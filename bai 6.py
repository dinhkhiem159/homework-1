import math

a = float(input("nhap a: "))
b = float(input("nhap b: "))
c = float(input("nhap c: "))
p = (a + b + c) / 2
dien_tich_tam_giac = math.sqrt(p * (p - a) * (p - b) * (p - c))
if (a + b > c) and (a + c > b) and (b + c > a):
    print(f"dientichtamgiacla: {dien_tich_tam_giac:.1f}")
else: 
    print("khong phai la tam giac")
    