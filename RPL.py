# Data menu menggunakan dictionary (lebih jelas)
menu_items = {
    "kopi": 10000,
    "teh": 8000,
    "roti": 12000
}

# Menyimpan semua pesanan
orders = []


def display_menu():
    """Menampilkan daftar menu"""
    print("\n=== MENU ===")
    for name, price in menu_items.items():
        print(f"{name} : Rp{price}")


def get_valid_integer(prompt):
    """Mengambil input integer dengan validasi"""
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Input harus berupa angka!")


def add_order():
    """Menambahkan pesanan baru"""
    print("\n=== TAMBAH PESANAN ===")
    
    customer_name = input("Nama: ").strip()
    menu_name = input("Menu: ").strip().lower()

    # Validasi menu
    if menu_name not in menu_items:
        print("Menu tidak tersedia!")
        return

    quantity = get_valid_integer("Jumlah: ")

    price = menu_items[menu_name]
    total_price = price * quantity

    # Simpan dalam bentuk dictionary
    order = {
        "nama": customer_name,
        "menu": menu_name,
        "jumlah": quantity,
        "total": total_price
    }

    orders.append(order)
    print("Pesanan berhasil ditambahkan!")


def show_orders():
    """Menampilkan semua pesanan"""
    print("\n=== DAFTAR PESANAN ===")

    if not orders:
        print("Belum ada pesanan.")
        return

    for i, order in enumerate(orders, start=1):
        print(
            f"{i}. Nama: {order['nama']} | "
            f"Menu: {order['menu']} | "
            f"Jumlah: {order['jumlah']} | "
            f"Total: Rp{order['total']}"
        )


def main():
    """Program utama"""
    while True:
        print("\n=== MENU UTAMA ===")
        print("1. Tampilkan Menu")
        print("2. Tambah Pesanan")
        print("3. Tampilkan Pesanan")
        print("4. Keluar")

        choice = input("Pilih: ").strip()

        if choice == "1":
            display_menu()
        elif choice == "2":
            add_order()
        elif choice == "3":
            show_orders()
        elif choice == "4":
            print("Terima kasih!")
            break
        else:
            print("Pilihan tidak valid!")


if __name__ == "__main__":
    main()
    t = h * j
    b.append([n, m, j, t])

def z():
    for i in b:
        print(i)

while True:
    print("1\n2\n3\n4")
    c = input()
    if c == "1":
        x()
    elif c == "2":
        y()
    elif c == "3":
        z()
    else:
        break