# 4.8 generate_adder

*New to these ideas? Start with the [Section 4 lesson](../../lessons/04.md).*

**New concept:** `for ... generate` with instances and a carry array signal.

In Section 3, `for ... generate` stamped out copies of simple assignments. It
can stamp out copies of **instances** too, which is how long regular structures
like ripple-carry adders are built.

Each stage needs the carry from the stage below it. The easiest way to wire that
up is a carry vector one bit longer than the adder, so that stage `i` reads
`c(i)` and writes `c(i+1)`:

```vhdl
signal c : std_logic_vector(4 downto 0);
...
c(0) <= carry_in;
g: for i in 0 to 3 generate
  u: entity work.cell port map (x => p(i), ci => c(i), co => c(i + 1), ...);
end generate g;
```

Written out, that's four instances in a chain:

```
c(4) <-[cell 3]<- c(3) <-[cell 2]<- c(2) <-[cell 1]<- c(1) <-[cell 0]<- c(0) = carry_in
```

Stage 0 reads `c(0)`, which you drive from the carry input; every other stage
reads the carry written by the stage below. No special case is needed.

<details class="verilog"><summary>Coming from Verilog?</summary>

Same as a `genvar` loop containing an instance.

</details>

## Task

Using the provided `full_adder(a, b, cin: in sl; s, cout: out sl)`, generate an
8-bit ripple-carry adder. Output every stage's carry-out on `couts`, where
`couts(7)` is the final carry.

![8 full adders generated in a ripple chain; every carry is also an output](diagram.svg)

## Ports

```vhdl
entity top_module is
  port (
    a, b  : in  std_logic_vector(7 downto 0);
    cin   : in  std_logic;
    sum   : out std_logic_vector(7 downto 0);
    couts : out std_logic_vector(7 downto 0)
  );
end entity top_module;
```

## Hints

<details><summary>Hint 1</summary>

Stage 0 takes `cin`; stage `i > 0` takes `couts(i-1)`.

</details>

<details><summary>Hint 2</summary>

A 9-bit internal carry vector avoids the special case for stage 0.

</details>

## Check

```
./check.py 4.8
```
