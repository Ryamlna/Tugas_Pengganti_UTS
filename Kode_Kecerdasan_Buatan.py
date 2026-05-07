import random
import math


PANJANG_GEN = 10
PANJANG_KROMOSOM = 20
UKURAN_POPULASI = 20
JUMLAH_GENERASI = 50
PC = 0.8
PM = 0.1

def buat_kromosom():

    kromosom = ""

    for i in range(PANJANG_KROMOSOM):
        kromosom += str(random.randint(0, 1))

    return kromosom

def inisialisasi_populasi():

    populasi = []

    for i in range(UKURAN_POPULASI):
        populasi.append(buat_kromosom())

    return populasi

def biner_ke_desimal(biner):

    return int(biner, 2)

def decode(biner):

    desimal = biner_ke_desimal(biner)

    real = -10 + (desimal / 1023) * 20

    return real

def fungsi_objektif(x1, x2):

    try:

        hasil = -(
            (
                math.sin(x1)
                * math.cos(x2)
                * math.tan(x1 + x2)
            )
            +
            (
                0.5 *
                math.exp(
                    1 - math.sqrt(x2 ** 2)
                )
            )
        )

        return hasil

    except:

        return 999999

def hitung_fitness(kromosom):

    gen_x1 = kromosom[:10]
    gen_x2 = kromosom[10:]

    x1 = decode(gen_x1)
    x2 = decode(gen_x2)

    nilai_fungsi = fungsi_objektif(x1, x2)

    fitness = 1 / (1 + abs(nilai_fungsi))

    return fitness, x1, x2, nilai_fungsi

def seleksi(populasi):

    kandidat1 = random.choice(populasi)
    kandidat2 = random.choice(populasi)

    if hitung_fitness(kandidat1)[0] > hitung_fitness(kandidat2)[0]:
        return kandidat1

    else:
        return kandidat2

def crossover(parent1, parent2):

    if random.random() < PC:

        titik = random.randint(1, PANJANG_KROMOSOM - 1)

        child1 = parent1[:titik] + parent2[titik:]
        child2 = parent2[:titik] + parent1[titik:]

        return child1, child2

    return parent1, parent2

def mutasi(kromosom):

    hasil = ""

    for bit in kromosom:

        if random.random() < PM:

            if bit == '0':
                hasil += '1'

            else:
                hasil += '0'

        else:
            hasil += bit

    return hasil

populasi = inisialisasi_populasi()

best_kromosom = ""
best_fitness = -1
best_x1 = 0
best_x2 = 0
best_nilai = 0

for generasi in range(JUMLAH_GENERASI):

    populasi_baru = []

    while len(populasi_baru) < UKURAN_POPULASI:

        parent1 = seleksi(populasi)
        parent2 = seleksi(populasi)

        child1, child2 = crossover(parent1, parent2)

        child1 = mutasi(child1)
        child2 = mutasi(child2)

        populasi_baru.append(child1)
        populasi_baru.append(child2)

    populasi = populasi_baru

    for kromosom in populasi:

        fitness, x1, x2, nilai = hitung_fitness(kromosom)

        if fitness > best_fitness:

            best_fitness = fitness
            best_kromosom = kromosom
            best_x1 = x1
            best_x2 = x2
            best_nilai = nilai

format_kromosom = [int(bit) for bit in best_kromosom]

print("===== HASIL TERBAIK =====")
print("Kromosom Terbaik :", format_kromosom)
print("Nilai x1 :", best_x1)
print("Nilai x2 :", best_x2)
print("Nilai Minimum Fungsi :", best_nilai)