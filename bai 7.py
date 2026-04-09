chuoi = input("nhap chuoi ki tu: ")
if len(chuoi) >= 20 and chuoi.islower():
    chu_cai_thu_5 = chuoi[4]
    chu_cai_thu_9 = chuoi[8]
    print(f"chucaithu5: {chu_cai_thu_5}")
    print(f"chucaithu9: {chu_cai_thu_9}")
else:
    print("chua_dung_roi")
