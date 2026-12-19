"""7-segment display encoder.

Maps a digit 0-9 to which of the 7 segments (a-g) light up,
and draws the digit in the terminal like a real display:

     _a_
    |   |
    f   b
    |_g_|
    |   |
    e   c
    |_d_|
"""

# Segments a b c d e f g for each digit (1 = on), common-cathode style
SEGMENTS = {
    0: "1111110",
    1: "0110000",
    2: "1101101",
    3: "1111001",
    4: "0110011",
    5: "1011011",
    6: "1011111",
    7: "1110000",
    8: "1111111",
    9: "1111011",
}


def draw(digit):
    a, b, c, d, e, f, g = SEGMENTS[digit]
    top = " _ " if a == "1" else "   "
    upper = ("|" if f == "1" else " ") + ("_" if g == "1" else " ") + \
            ("|" if b == "1" else " ")
    lower = ("|" if e == "1" else " ") + ("_" if d == "1" else " ") + \
            ("|" if c == "1" else " ")
    return [top, upper, lower]


def main():
    print("7-Segment Display Encoder (segments a b c d e f g)")
    for digit in range(10):
        print(f"  {digit} -> {SEGMENTS[digit]}")
    print("\nDrawing all digits:")
    rows = [draw(d) for d in range(10)]
    for line in range(3):
        print("  ".join(rows[d][line] for d in range(10)))


if __name__ == "__main__":
    main()
