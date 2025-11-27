# main.py

from graph import Graph

def main():
    g = Graph()

    print("\nCHỌN KIỂU DỮ LIỆU ĐỒ THỊ")
    print("1. Ma trận kề (AM.txt)")
    print("2. Danh sách kề (AL.txt)")
    print("3. Danh sách cạnh (EL.txt)")

    choice = int(input("Nhập lựa chọn (1-3): "))

    if choice == 1:
        g.load_from_am("AM.txt")
    elif choice == 2:
        g.load_from_al("AL.txt")
    elif choice == 3:
        g.load_from_el("EL.txt")
    else:
        print("Lựa chọn không hợp lệ!")
        return

    print("\nCHỌN THUẬT TOÁN DUYỆT")
    print("1. DFS")
    print("2. BFS")

    algo = int(input("Nhập lựa chọn (1-2): "))

    start = input("\nNhập đỉnh bắt đầu (ví dụ: A): ").upper()

    if algo == 1:
        result = g.dfs(start)
        print("\nKết quả duyệt DFS:")
    elif algo == 2:
        result = g.bfs(start)
        print("\nKết quả duyệt BFS:")
    else:
        print("Lựa chọn không hợp lệ!")
        return

    print(" → ".join(result))


if __name__ == "__main__":
    main()
