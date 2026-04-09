c = input("nhap chu cai hoa: ")
if c == "A":
    ket_qua = "z"
else:
    chu_thuong = c.lower()
    ma_so = ord(chu_thuong)
    ket_qua = chr(ma_so - 1)
print(f"in ra duoc: {ket_qua}")