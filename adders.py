"""Half adder, full adder and a 4-bit ripple-carry adder.

Half adder:  Sum = A XOR B,          Carry = A AND B
Full adder:  adds a carry-in too, so adders can be chained.
Chaining 4 full adders makes a 4-bit adder - the heart of an ALU.
"""


def half_adder(a, b):
    return a ^ b, a & b              # sum, carry


def full_adder(a, b, carry_in):
    sum1, carry1 = half_adder(a, b)
    total, carry2 = half_adder(sum1, carry_in)
    return total, carry1 | carry2    # sum, carry out


def add_4bit(a, b):
    """Add two 4-bit numbers bit by bit, LSB first."""
    result = 0
    carry = 0
    for i in range(4):
        bit_a = (a >> i) & 1
        bit_b = (b >> i) & 1
        total, carry = full_adder(bit_a, bit_b, carry)
        result |= total << i
    return result, carry


def main():
    print("Full adder truth table")
    print("A B Cin | Sum Cout")
    print("--------+---------")
    for a in (0, 1):
        for b in (0, 1):
            for cin in (0, 1):
                s, cout = full_adder(a, b, cin)
                print(f"{a} {b}  {cin}  |  {s}    {cout}")

    print("\n4-bit adder examples")
    for a, b in [(5, 3), (9, 6), (15, 1), (12, 10)]:
        result, carry = add_4bit(a, b)
        note = " (overflow, carry out = 1)" if carry else ""
        print(f"  {a:2d} ({a:04b}) + {b:2d} ({b:04b}) = "
              f"{result:2d} ({result:04b}){note}")


if __name__ == "__main__":
    main()
