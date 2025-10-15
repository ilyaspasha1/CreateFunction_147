#1
def konversi_suhu(value,suhu):
    if suhu == 'C':
        #mengonversy celsius ke farhenit
        return (value * 9/5) /32
    elif suhu == 'F':
        #Mengonversy Fahrenhet ke celsius
        return (value -32) *5/9
    else:
        raise ValueError ("suhu tidal vaild . Gunakan"\
                          " 'C' untuk celsius atau 'F' untuk fahrenhent .")
print(konversi_suhu(200,'C'))
print(konversi_suhu(38,'F'))
#2
# luas_lingkaran = lambda jari_jari: 3.14 * (jari_jari ** 2)

# n = float(input("Masukkan nilai jari-jari lingkaran: "))

# print("Luas lingkaran dengan jari-jari", n, "adalah:", luas_lingkaran(n))