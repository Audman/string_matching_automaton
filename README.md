# String Matching Finite Automaton

Demonstrates the string matching algorithm on a fixed pattern and text over the binary alphabet `{a, b}`.

## How it works

For a pattern `P[1..m]`, the automaton has `m + 1` states `{0, 1, ..., m}`:

`delta[q][col]` gives the next state when in state `q` and reading character `c`, where:
- `col = 0` for `'a'`
- `col = 1` for `'b'`

## Requirements

Python 3. No external libraries needed.

**Windows:**
```bash
python script.py
```

**Linux:**
```bash
python3 script.py
```
