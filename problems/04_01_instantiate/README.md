# 4.1 instantiate

*New to these ideas? Start with the [Section 4 lesson](../../lessons/04.md).*

**New concept:** direct entity instantiation `u0: entity work.mod_a port map (...)` with named association `=>`.

Every problem in this section ships one or more ready-made designs in
`provided/`. The grader compiles them alongside yours, so you can use them
without editing them.

Using one is like placing a chip on a circuit board: you put down a copy, give
it a reference name, and connect each of its pins to one of your wires. That's
a **direct entity instantiation**. It names the library (`work` holds your
designs and the provided ones), the entity, and how each of its ports
connects:

```vhdl
u_inv: entity work.inverter
  port map (
    din  => sensor,       -- formal (the sub-module's port) => actual (your signal)
    dout => sensor_n
  );
```

Every instance needs a label (`u_inv` above). The arrow points from the
sub-module's port name to the signal it connects to, regardless of direction.

<details class="verilog"><summary>Coming from Verilog?</summary>

`mod_a u0 (.in1(a), .in2(b), .o(y));` becomes `u0: entity work.mod_a port map (in1 => a, in2 => b, o => y);`.

</details>

## Task

The provided `mod_a(in1, in2: in sl; o: out sl)` computes `o = in1 AND NOT in2`.
Instantiate it with `a → in1`, `b → in2`, and `o → y`.

![top_module instantiates mod_a as u0](diagram.svg)

## Ports

```vhdl
entity top_module is
  port (
    a, b : in  std_logic;
    y    : out std_logic
  );
end entity top_module;
```

## Hints

<details><summary>Hint 1</summary>

Inside the architecture body: `u0: entity work.mod_a port map (in1 => a, in2 => b, o => y);`

</details>

## Check

```
./check.py 4.1
```
