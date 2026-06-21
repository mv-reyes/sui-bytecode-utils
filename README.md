# sui-bytecode-utils

Small Python tools for working with Sui Move disassembly (`sui move disassemble` output). No deps.

## usage

```
python disasm.py dump.txt liquidate      # print one function body
python calls.py body.txt                 # list its call targets
```

Pair with `grep -n` for field references. A missing string is not a missing check; trace the callees.
