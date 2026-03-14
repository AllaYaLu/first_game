import os
import random
import time

# Константы цветов
RED, BLUE, GREEN, GRAY, RESET = "\033[91m", "\033[94m", "\033[92m", "\033[90m", "\033[0m"


def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')


def draw_board(board):
    print(f"\n{GRAY}  0 1 2{RESET}")
    for i, row in enumerate(board):
        cells = [(f"{RED}X{RESET}" if c == "X" else f"{BLUE}0{RESET}" if c == "0" else f"{GRAY}·{RESET}") for c in row]
        print(f"{GRAY}{i}{RESET} " + " ".join(cells))


def check_win(board, s):
    for i in range(3):
        if all(board[i][j] == s for j in range(3)) or all(board[j][i] == s for j in range(3)):
            return True
    return all(board[i][i] == s for i in range(3)) or all(board[i][2 - i] == s for i in range(3))


def get_free_cells(board):
    return [(r, c) for r in range(3) for c in range(3) if board[r][c] == "·"]


def get_computer_move(board, computer_symbol, player_symbol):
    """Логика ИИ: победа -> защита -> случайный ход."""
    free_cells = get_free_cells(board)

    # 1. Попытка победить
    for r, c in free_cells:
        board[r][c] = computer_symbol
        if check_win(board, computer_symbol):
            return r, c
        board[r][c] = "·"  # откатываем

    # 2. Блокировка игрока
    for r, c in free_cells:
        board[r][c] = player_symbol
        if check_win(board, player_symbol):
            board[r][c] = "·"  # очищаем перед возвратом
            return r, c
        board[r][c] = "·"

    # 3. Случайный ход
    return random.choice(free_cells)


def play_game():
    board = [["·" for _ in range(3)] for _ in range(3)]
    clear_screen()
    print(f"{GREEN}--- КРЕСТИКИ-НОЛИКИ ПРОТИВ ИИ ---{RESET}")

    choice = input("Выберите свой символ (X / 0): ").upper().strip()
    user = "X" if choice in ["X", "Х"] else "0"
    ai = "0" if user == "X" else "X"

    current_turn = "X"  # X всегда начинают

    while True:
        clear_screen()
        draw_board(board)

        if current_turn == user:
            print(f"Ваш ход ({user}):")
            try:
                r, c = map(int, input("Строка и столбец: ").split())
                if board[r][c] != "·": raise IndexError
            except (ValueError, IndexError):
                print("Ошибка! Введите свободные координаты 0-2.");
                time.sleep(1);
                continue
        else:
            print("Компьютер думает...");
            time.sleep(1)
            r, c = get_computer_move(board, ai, user)

        board[r][c] = current_turn

        if check_win(board, current_turn):
            clear_screen();
            draw_board(board)
            print(f"{GREEN if current_turn == user else RED}Победил {current_turn}!{RESET}")
            break

        if not get_free_cells(board):
            clear_screen();
            draw_board(board)
            print(f"{GRAY}Ничья!{RESET}");
            break

        current_turn = ai if current_turn == user else user


if __name__ == "__main__":
    while True:
        play_game()
        if input("\nЕще раз? (д/н): ").lower() not in ['д', 'y', 'да']: break
