# 36. Valid Sudoku — Medium
# https://leetcode.com/problems/valid-sudoku/
# Pattern: hashing — counter per row, set per column and per 3x3 box
# Time: O(81) = O(1) | Space: O(81) = O(1)
# Problem (summary): check a partially filled 9x9 board: no digit may repeat in any row,
# any column or any 3x3 box. Empty cells are ".". The board does not have to be solvable.
# Key idea: (r // 3, c // 3) is the "address" of the 3x3 box a cell belongs to, so one dict
# keyed by that tuple holds a set of digits seen per box. Columns: same, keyed by c.
# Mistakes hit: `for x in board` gives whole rows, not cells; checked the wrong dict;
# skipped "." needed; row counter must reset per row; check loop placed outside the row loop;
# boxes dict reset inside the row loop; `box not in boxes[box]` instead of `box not in boxes`.
# TODO: rewrite with helper functions (rows / cols / boxes).


class Solution:
    def isValidSudoku(self, board: list[list[str]]) -> bool:
        for row in board:
            count = {}
            for cell in row:
                if cell == ".":
                    continue
                if cell not in count:
                    count[cell] = 1
                else:
                    count[cell] += 1

            for x in count:
                if count[x] != 1:
                    return False

        boxes = {}
        cols = {}
        for r in range(9):
            for c in range(9):
                cell = board[r][c]
                box = (r // 3, c // 3)

                if cell == ".":
                    continue

                if box not in boxes:
                    boxes[box] = set()
                if cell in boxes[box]:
                    return False
                boxes[box].add(cell)

                if c not in cols:
                    cols[c] = set()
                if cell in cols[c]:
                    return False
                cols[c].add(cell)

        return True


if __name__ == "__main__":
    s = Solution()
    valid = [
        ["5", "3", ".", ".", "7", ".", ".", ".", "."],
        ["6", ".", ".", "1", "9", "5", ".", ".", "."],
        [".", "9", "8", ".", ".", ".", ".", "6", "."],
        ["8", ".", ".", ".", "6", ".", ".", ".", "3"],
        ["4", ".", ".", "8", ".", "3", ".", ".", "1"],
        ["7", ".", ".", ".", "2", ".", ".", ".", "6"],
        [".", "6", ".", ".", ".", ".", "2", "8", "."],
        [".", ".", ".", "4", "1", "9", ".", ".", "5"],
        [".", ".", ".", ".", "8", ".", ".", "7", "9"],
    ]
    print(s.isValidSudoku(valid))  # True
    col_dup = [r[:] for r in valid]
    col_dup[0][0] = "8"
    print(s.isValidSudoku(col_dup))  # False (column 0 and box)
    box_dup = [r[:] for r in valid]
    box_dup[1][1] = "9"
    print(s.isValidSudoku(box_dup))  # False (box only)
