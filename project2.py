"""משחק איקס עיגול לשני שחקנים באותו מחשב."""

EMPTY = " "
PLAYERS = ("X", "O")


def new_board():
    return [[EMPTY for _ in range(3)] for _ in range(3)]


def print_board(board):
    print()
    for row_index, row in enumerate(board):
        cells = " | ".join(cell if cell != EMPTY else " " for cell in row)
        print(f"  {cells}")
        if row_index < 2:
            print(" ---+---+---")
    print()
    print("  שורות ועמודות: 1, 2 או 3")
    print()


def winner(board):
    lines = []
    lines.extend(board)
    lines.extend([[board[r][c] for r in range(3)] for c in range(3)])
    lines.append([board[i][i] for i in range(3)])
    lines.append([board[i][2 - i] for i in range(3)])

    for line in lines:
        if line[0] != EMPTY and line[0] == line[1] == line[2]:
            return line[0]
    return None


def board_full(board):
    return all(cell != EMPTY for row in board for cell in row)


def ask_move(board, player):
    while True:
        raw = input(f"שחקן {player}, בחר שורה ועמודה (למשל 1 2): ").strip()
        parts = raw.replace(",", " ").split()
        if len(parts) != 2:
            print("יש להזין שני מספרים: שורה ועמודה.")
            continue
        try:
            row = int(parts[0]) - 1
            col = int(parts[1]) - 1
        except ValueError:
            print("יש להזין מספרים בלבד.")
            continue
        if not (0 <= row <= 2 and 0 <= col <= 2):
            print("המספרים חייבים להיות בין 1 ל-3.")
            continue
        if board[row][col] != EMPTY:
            print("המשבצת הזו כבר תפוסה.")
            continue
        return row, col


def play_game():
    board = new_board()
    turn = 0

    print("איקס עיגול")
    print("שחקן X מתחיל. הזינו שורה ואז עמודה.")

    while True:
        print_board(board)
        player = PLAYERS[turn % 2]
        row, col = ask_move(board, player)
        board[row][col] = player

        found = winner(board)
        if found:
            print_board(board)
            print(f"שחקן {found} ניצח!")
            return
        if board_full(board):
            print_board(board)
            print("תיקו!")
            return
        turn += 1


def main():
    while True:
        play_game()
        again = input("לשחק שוב? (כ/ל): ").strip().lower()
        if again not in ("כ", "כן", "y", "yes"):
            print("להתראות!")
            break


if __name__ == "__main__":
    main()
