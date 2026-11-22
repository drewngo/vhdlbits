# 5.1 comb_process

*New to these ideas? Start with the [Section 5 lesson](../../lessons/05.md).*

**New concept:** a combinational process, `process(all)`: describing logic as a short recipe that re-runs whenever an input changes.

A **process** lets you describe logic as a recipe: a block of statements
(`if`, `case`, loops) that run top to bottom. The list in parentheses is the
**sensitivity list**, which says when the recipe re-runs. `process(all)` means
"whenever any signal read inside changes", which is what you want for
combinational logic (gates, with no memory).

```vhdl
process(all)
begin
  alarm <= smoke or heat;
end process;
```

Every time `smoke` or `heat` changes, the process runs, in zero simulated
time, and `alarm` follows. The hardware is a single OR gate, exactly as if you
had written `alarm <= smoke or heat;` outside the process.

From the outside, the whole process is **one concurrent statement**, sitting
side by side with ordinary `<=` assignments in the architecture. Only the
lines *inside* it run in order. The Section 5 lesson explains the full
simulation model; it's worth reading before this section.

<details class="verilog"><summary>Coming from Verilog?</summary>

`always @(*)` becomes `process(all)`, and `begin ... end` becomes `begin ... end process;`. Inside a process, `<=` is still the signal assignment.

</details>

## Task

Compute `a AND b` twice: once as a concurrent assignment (`y_conc`) and once inside a `process(all)` (`y_proc`).

## Ports

```vhdl
entity top_module is
  port (
    a, b           : in  std_logic;
    y_conc, y_proc : out std_logic
  );
end entity top_module;
```

## Hints

<details><summary>Hint 1</summary>

The process body is a single line, the same as the concurrent one.

</details>

## Check

```
./check.py 5.1
```
