# 2.1 wire

*New to these ideas? Start with the [Section 2 lesson](../../lessons/02.md).*

**New concept:** `<=` connects a signal to a value: a permanent wire, not a one-time copy.

A signal assignment in the architecture body is a permanent connection, like a
wire on a circuit board. It isn't executed once: whenever the right-hand side
changes, the left-hand side follows.

```vhdl
led_green <= sensor_ok;
```

The arrow points from the source to the destination: `y <= a` means "`y` is
driven by `a`". You can drive an `out` port and read an `in` port. (VHDL-2008,
which this site uses, also lets you read back an `out` port inside the
architecture; older VHDL didn't.)

<details class="verilog"><summary>Coming from Verilog?</summary>

`assign y = a;` becomes `y <= a;`. There is no `assign` keyword. In VHDL `=` is only ever a comparison; variables (Section 5) are assigned with `:=`.

</details>

## Task

Connect input `a` straight to output `y`.

![a wire from a to y](diagram.svg)

## Ports

```vhdl
entity top_module is
  port (
    a : in  std_logic;
    y : out std_logic
  );
end entity top_module;
```

## Hints

<details><summary>Hint 1</summary>

`y <= a;`

</details>

## Check

```
./check.py 2.1
```
