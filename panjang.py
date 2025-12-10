panjang = ['km', 'hm', 'dam','m','dm','cm','mm']
berat = ['kg','hg','dag','g','dg','cg','mg']


def satuanPanjang():
    angka = float(input('masukkan angka : '))
    dari = input('dari :')
    ke = input('ke :')
    hasil = angka

    if panjang.index(dari) < panjang.index(ke):
        for i in range(panjang.index(ke) - panjang.index(dari)):
            hasil *=10
    else:
        for i in range(panjang.index(dari) - panjang.index(ke)):
            hasil /= 10
    print('{} {} = {} {}'.format(angka, dari, hasil,ke))



def satuanBerat():
    angka = float(input('masukkan angka : '))
    dari = input('dari :')
    ke = input('ke :')
    hasil = angka

    if berat.index(dari) < berat.index(ke):
        for i in range(berat.index(ke) - berat.index(dari)):
            hasil *= 10
    else:
        for i in range(berat.index(dari) - berat.index(ke)):
            hasil /= 10
            print('{} {} = {} {}'.format(angka, dari, hasil, ke))

def runApp():
    print('==== SELAMAT DATANG DI KALKULATOR LEPAA ====')
    print('[1]. SATUAN PANJANG')
    print('[2]. SATUAN BERAT')
    mode = input('Kamu mau kalkulator apa (1/2) : ')

    if mode == '1':
        satuanPanjang()
    elif mode == '2':
        satuanBerat()
    print('===================')

while True:
    runApp()      