# 7.9 mux2_wide

*New to these ideas? Start with the [Section 7 lesson](../../lessons/07.md).*

**New concept:** wide muxes are still one line.

`when ... else` works on vectors of any width, so a 100-bit mux reads exactly like
a 1-bit one.

<details class="verilog"><summary>Coming from Verilog?</summary>

`sel ? b : a` becomes `b when sel = '1' else a`.

</details>

## Task

100-bit 2-to-1 mux: `y = b` when `sel = '1'`, else `a`.

![a 100-bit 2-to-1 mux](diagram.svg)

## Ports

```vhdl
entity top_module is
  port (
    a, b : in  std_logic_vector(99 downto 0);
    sel  : in  std_logic;
    y    : out std_logic_vector(99 downto 0)
  );
end entity top_module;
```

## Hints

<details><summary>Hint 1</summary>

One line.

</details>

## Check

```
./check.py 7.9
```
