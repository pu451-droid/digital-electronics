"""D flip-flop and a shift register simulation.

A D flip-flop stores 1 bit: on each clock edge, Q becomes D.
Chaining flip-flops makes a shift register - bits move one place
per clock tick (used in serial communication and LED displays).
"""


class DFlipFlop:
    def __init__(self):
        self.q = 0

    def clock(self, d):
        self.q = d
        return self.q


def main():
    print("D flip-flop: Q follows D on each clock edge")
    ff = DFlipFlop()
    for d in [0, 1, 1, 0, 1, 0, 0, 1]:
        print(f"  D = {d}  ->  Q = {ff.clock(d)}")

    print("\n4-bit shift register shifting in 1, 0, 1, 1:")
    register = [DFlipFlop() for _ in range(4)]
    for bit in [1, 0, 1, 1, 0, 0]:
        # Each flip-flop takes the previous one's old value
        values = [ff.q for ff in register]
        register[0].clock(bit)
        for i in range(1, 4):
            register[i].clock(values[i - 1])
        state = "".join(str(ff.q) for ff in register)
        print(f"  shift in {bit} -> register = {state}")


if __name__ == "__main__":
    main()
