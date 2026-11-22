# 3.7 bit_reverse

*New to these ideas? Start with the [Section 3 lesson](../../lessons/03.md).*

**New concept:** `for ... generate`, or a loop in a process. VHDL has no built-in reverse operator.

A `for ... generate` is a copy machine for hardware. It doesn't run like a
loop in a program: before simulation starts, the tool stamps out one copy of
the body for each value of `i`, with `i` replaced by that number.

```vhdl
gen_inv: for i in 0 to 3 generate      -- this...
  q(i) <= not d(i);
end generate gen_inv;

q(0) <= not d(0);                      -- ...means exactly this
q(1) <= not d(1);
q(2) <= not d(2);
q(3) <= not d(3);
```

All the copies exist at once, side by side, like any other concurrent
statements. Because `i` is a plain number in each copy, you can do arithmetic
with it in an index, such as `d(3 - i)`. Generate statements need a label
(`gen_inv:` above).

A good check for any generate: write out the copies for the first and last
values of `i` by hand, and see whether they connect the wires you meant.

<details class="verilog"><summary>Coming from Verilog?</summary>

A Verilog `generate for` with a `genvar` maps directly; VHDL needs no separate genvar declaration.

</details>

## Task

Reverse the bit order: `dout(i) = din(7-i)`.

![bit reverse: dout(i) = din(7 - i)](diagram.svg)

## Ports

```vhdl
entity top_module is
  port (
    din  : in  std_logic_vector(7 downto 0);
    dout : out std_logic_vector(7 downto 0)
  );
end entity top_module;
```

## Hints

<details><summary>Hint 1</summary>

Written out by hand, the copy for `i = 0` is `dout(0) <= din(7);` and the copy for `i = 7` is `dout(7) <= din(0);`. What's the pattern in terms of `i`?

</details>

<details><summary>Hint 2</summary>

`dout(i) <= din(7 - i);` inside a labelled `for i in 0 to 7 generate`.

</details>

## Check

```
./check.py 3.7
```
