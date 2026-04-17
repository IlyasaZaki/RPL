# Menu items dengan nama yang jelas
menu_items = [["kopi", 10000], ["teh", 8000], ["roti", 12000]]
orders = []

def display_menu():
    """Menampilkan semua menu dan harganya"""
    for item in menu_items:
        print(f"{item[0]}: Rp{item[1]}")

def add_order():
    """Menambah pesanan baru"""
    customer_name = input("Nama: ")
    menu_name = input("Menu: ")
    quantity = int(input("Jumlah: "))
    
    price = 0
    for item in menu_items:
        if item[0] == menu_name:
            price = item[1]
            break
    
    total_price = price * quantity
    orders.append([customer_name, menu_name, quantity, total_price])

def show_orders():
    """Menampilkan semua pesanan"""
    for order in orders:
        print(order)

def main():
    """Menu utama aplikasi"""
    while True:
        print("\n1. Tampil Menu\n2. Tambah Pesanan\n3. Tampil Pesanan\n4. Keluar")
        choice = input("Pilih: ")
        
        if choice == "1":
            display_menu()
        elif choice == "2":
            add_order()
        elif choice == "3":
            show_orders()
        else:
            break

if __name__ == "__main__":
    main()