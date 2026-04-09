c = input("nhap ki tu: ")
if c.isupper():
    ket_qua = c.lower()
elif c.islower():
    ket_qua = c.upper()
else:
    c = c
print(f'dau ra: {ket_qua}')