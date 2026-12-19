"""Multiplexer (MUX) simulation.

A 4-to-1 multiplexer picks one of 4 inputs using 2 select lines,
like a rotary switch controlled by bits. MUXes are used everywhere:
data routing, ALU operation selection, display scanning.
"""


def mux_4to1(inputs, s1, s0):
    """inputs: list of 4 bits. s1 s0 choose which one reaches output."""
    select = (s1 << 1) | s0
    return inputs[select]


def main():
    inputs = [1, 0, 1, 1]    # I0 I1 I2 I3
    print(f"Inputs I0..I3 = {inputs}")
    print("S1 S0 | Selected | Output")
    print("------+----------+-------")
    for s1 in (0, 1):
        for s0 in (0, 1):
            select = (s1 << 1) | s0
            print(f" {s1}  {s0} |    I{select}    |   {mux_4to1(inputs, s1, s0)}")


if __name__ == "__main__":
    main()
