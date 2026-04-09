Ten_chu_ho = input("nhaptenchuho: ")
dien_ke_thang_truoc = int(input("nhapchisodienkethangtruoc: "))
dien_ke_thang_nay = int(input("nhapchisodienkethangnay: "))
so_dien = dien_ke_thang_nay - dien_ke_thang_truoc
tien_dien = 0
if so_dien <= 50:
    tien_dien = so_dien * 50
elif so_dien <= 100:
    tien_dien = (50 * 1984) + ((so_dien - 50) * 2050) 
elif so_dien <= 200:
    tien_dien = (50 * 1981) + (50 * 2050) + ((so_dien - 100) * 2998)
elif so_dien <= 300:
    tien_dien = (50 * 1981) + (50 * 2050) + (100 * 2380) + ((so_dien - 200) * 2998)
elif so_dien <= 400:
    tien_dien = (50 * 1981) + (50 * 2050) + (100 * 2380) + (100 * 2998) + ((so_dien - 300) * 3350)
elif so_dien >= 401:
    tien_dien = (50 * 1981) + (50 * 2050) + (100 * 2380) + (100 * 2998) + (100 * 3350) + ((so_dien - 400) * 3460)

tong_tien = tien_dien * 1.08
tien_phai_tra = round(tong_tien)
print(f"tenchuho: {Ten_chu_ho}")
print(f"tongtien: {tien_phai_tra}")