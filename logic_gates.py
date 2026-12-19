"""Logic gates simulation.

AND, OR, NOT, NAND, NOR, XOR, XNOR as Python functions, with
truth tables printed for each two-input gate.
"""


def AND(a, b): return a & b
def OR(a, b): return a | b
def NOT(a): return 1 - a
def NAND(a, b): return NOT(AND(a, b))
def NOR(a, b): return NOT(OR(a, b))
def XOR(a, b): return a ^ b
def XNOR(a, b): return NOT(XOR(a, b))


GATES = {"AND": AND, "OR": OR, "NAND": NAND, "NOR": NOR,
         "XOR": XOR, "XNOR": XNOR}


def main():
    for name, gate in GATES.items():
        print(f"\n{name} gate")
        print("A B | Y")
        print("----+--")
        for a in (0, 1):
            for b in (0, 1):
                print(f"{a} {b} | {gate(a, b)}")
    print("\nNOT gate")
    print("A | Y")
    print("--+--")
    for a in (0, 1):
        print(f"{a} | {NOT(a)}")


if __name__ == "__main__":
    main()
