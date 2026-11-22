# 3.15 gray_decode

*New to these ideas? Start with the [Section 3 lesson](../../lessons/03.md).*

**New concept:** an inherently serial dependency expressed in a loop.

So far every output bit could be written down on its own. Here each bit
depends on the bit computed just before it, which makes a step-by-step recipe
the clearest description. That's what a **process** is for. The Section 3
lesson introduces it, and Section 5 covers it fully.

```vhdl
process(all)                       -- re-run whenever any input changes
  variable acc : std_logic;        -- a scratch value, private to the process
begin
  acc := '0';                      -- := updates a variable immediately
  for i in v'high downto 0 loop    -- steps run top to bottom, in zero time
    acc := acc or v(i);            -- uses the previous step's acc
    seen(i) <= acc;                -- '1' from the highest set bit downward
  end loop;
end process;
```

Inside a process, lines run in order like a recipe, and a **variable**
(assigned with `:=`) takes its new value at once, so each step sees the
previous step's result. The loop still describes hardware: the tool unrolls it
into one OR gate per bit, chained together, and `acc` is just the name of the
wire between one gate and the next. Nothing is stored.

For this problem, the same shape works with a different operation in the
chain, and the variable holding the running binary bit.

<details class="verilog"><summary>Coming from Verilog?</summary>

It's like an `always @(*)` with a blocking-assignment loop.

</details>

## Task

Convert Gray code back to binary. The MSB passes through unchanged; each lower
binary bit is the XOR of the Gray bit with the binary bit above it:
`b(i) = b(i+1) XOR g(i)`.

![Gray decode: b7 = g7, then b(i) = b(i+1) xor g(i), rippling from MSB to LSB](diagram.svg)

## Ports

```vhdl
entity top_module is
  port (
    g : in  std_logic_vector(7 downto 0);
    b : out std_logic_vector(7 downto 0)
  );
end entity top_module;
```

## Hints

<details><summary>Hint 1</summary>

Iterate from bit 7 down to 0, carrying the running XOR in a variable.

</details>

<details><summary>Hint 2</summary>

Equivalently, `b(i)` is the XOR of `g(7 downto i)`, so a generate with `xor g(7 downto i)` works too.

</details>

## Check

```
./check.py 3.15
```
