# 3.12 neighbor_xor

*New to these ideas? Start with the [Section 3 lesson](../../lessons/03.md).*

**New concept:** index arithmetic with wraparound in a generate loop.

Generate indices are integers, so the usual integer operators work: `+`, `-`,
`*`, and `mod` (the remainder after division). `mod` is the tool for
wraparound: `(i + 1) mod 8` equals `i + 1` for `i` from 0 to 6, and wraps to
`0` when `i = 7`. Without it, the last copy would index a bit that doesn't
exist.

```vhdl
g: for i in 0 to 7 generate
  prev_bit(i) <= v((i + 7) mod 8);    -- neighbour to the right, wrapping
end generate g;
```

<details class="verilog"><summary>Coming from Verilog?</summary>

Same idea as a `genvar` loop; `%` is `mod` (or `rem`).

</details>

## Task

`y(i) = din(i) XOR din((i+1) mod 16)` for every bit.

![y(i) = din(i) xor din((i+1) mod 16); bit 15 wraps around to bit 0](diagram.svg)

## Ports

```vhdl
entity top_module is
  port (
    din : in  std_logic_vector(15 downto 0);
    y   : out std_logic_vector(15 downto 0)
  );
end entity top_module;
```

## Hints

<details><summary>Hint 1</summary>

Bit 15's neighbour is bit 0.

</details>

## Check

```
./check.py 3.12
```
