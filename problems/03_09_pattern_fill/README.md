# 3.9 pattern_fill

*New to these ideas? Start with the [Section 3 lesson](../../lessons/03.md).*

**New concept:** building a vector by repeated concatenation or a generate loop.

VHDL has no "repeat this pattern N times" operator. Short repeats are just
written out with `&`. Longer ones use a generate where each copy drives one
*slice* of the output, with the slice's bounds computed from `i`:

```vhdl
g: for i in 0 to 7 generate
  wide(2*i+1 downto 2*i) <= pair;
end generate g;
```

Copy `i = 0` drives bits `1 downto 0`, copy `i = 1` drives `3 downto 2`, and
so on up to `i = 7`, which drives `15 downto 14`. Together the copies cover all
16 bits exactly once.

<details class="verilog"><summary>Coming from Verilog?</summary>

`{4{pat}}` has no direct equivalent.

</details>

## Task

`dout` is the 4-bit input `pat` repeated four times.

![dout is pat repeated four times](diagram.svg)

## Ports

```vhdl
entity top_module is
  port (
    pat  : in  std_logic_vector(3 downto 0);
    dout : out std_logic_vector(15 downto 0)
  );
end entity top_module;
```

## Hints

<details><summary>Hint 1</summary>

`pat & pat & pat & pat` works. Try the generate-loop version too.

</details>

## Check

```
./check.py 3.9
```
