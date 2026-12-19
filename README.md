# Digital Electronics 🔢

Python simulations of the digital building blocks I'm learning as an
ECE student at Shiv Nadar University. No hardware needed — each script
prints truth tables or step-by-step behaviour so the logic is easy to
follow. Plain Python 3, no dependencies.

## Scripts

| File | What it simulates |
|---|---|
| `logic_gates.py` | AND, OR, NOT, NAND, NOR, XOR, XNOR with truth tables |
| `adders.py` | Half adder, full adder, and a 4-bit ripple-carry adder |
| `multiplexer.py` | 4-to-1 multiplexer with select lines |
| `flip_flop.py` | D flip-flop and a 4-bit shift register |
| `seven_segment.py` | Digit → segment (a–g) encoding, drawn in the terminal |

## Run

```bash
python3 logic_gates.py
python3 adders.py
python3 multiplexer.py
python3 flip_flop.py
python3 seven_segment.py
```

## Example

```text
$ python3 adders.py
4-bit adder examples
   5 (0101) +  3 (0011) =  8 (1000)
   9 (1001) +  6 (0110) = 15 (1111)
  15 (1111) +  1 (0001) =  0 (0000) (overflow, carry out = 1)
```

## Author

**Puneet Singh** — ECE undergraduate, Shiv Nadar University.
