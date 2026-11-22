# 5.2 clocked_process

*New to these ideas? Start with the [Section 5 lesson](../../lessons/05.md).*

**New concept:** `process(clk)` + `if rising_edge(clk) then`.

A **flip-flop** is a one-bit memory: at each **rising edge** of the clock (the
instant it goes from `'0'` to `'1'`) it copies its input to its output, and
the rest of the time its output holds still. You describe one with a process
that wakes on the clock and only acts on its rising edge:

```vhdl
process(clk)
begin
  if rising_edge(clk) then
    q <= d;
  end if;
end process;
```

`rising_edge(clk)` is true only at the instant `clk` goes from `'0'` to `'1'`.
**Every signal assigned inside that `if` becomes a flip-flop** (a register),
whatever the expression. `y <= a xor b;` inside it means "an XOR gate feeding
a flip-flop", so `y` shows `a xor b` as it was at the last rising edge.

<details class="verilog"><summary>Coming from Verilog?</summary>

`always @(posedge clk) q <= d;` becomes the process above.

</details>

## Task

Compute `a XOR b` three ways: concurrently (`y_conc`), in a combinational
`process(all)` (`y_comb`), and registered in a clocked process (`y_ff`).

`y_conc` and `y_comb` are identical; `y_ff` lags by one clock.

![a xor b drives y_conc and y_comb directly, and y_ff through a flip-flop](diagram.svg)

## Ports

```vhdl
entity top_module is
  port (
    clk, a, b            : in  std_logic;
    y_conc, y_comb, y_ff : out std_logic
  );
end entity top_module;
```

## Hints

<details><summary>Hint 1</summary>

Three statements: one concurrent assignment and two processes.

</details>

## Check

```
./check.py 5.2
```
