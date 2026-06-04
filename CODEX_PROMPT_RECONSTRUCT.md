# Task for Codex: reconstruct readable Python from PyHydra CPython 3.13 bytecode

Target file:
`layer3_from_bigconst.pyc`

Important rules:
- Do not execute the payload.
- Work statically only.
- Do not run imported code from the payload.
- Load the `.pyc` by reading bytes and using `marshal.loads(data[16:])`.
- Reconstruct readable Python source from bytecode/code objects.
- It is OK if the result is not 100% original source; mark uncertain blocks as TODO.

Steps:
1. Use `inspect_pyc_static.py` to dump metadata and discover code objects.
2. Identify meaningful functions and ignore junk, anti-decompile traps, insults, and decoys.
3. Prioritize reconstructing these functions:
   - super_decode_api
   - super_decode
   - xor_str
   - save_key_free
   - load_key_free
   - get_device_id
   - get_ip
   - check_connection
   - checkver
   - enc
   - dec
   - save_key_vip
   - load_key_vip
   - tao_key_api
   - check_key_api
   - check_key_vip
   - show_key_info
   - xu_ly_key
4. Write output into:
   - reconstructed/main_reconstructed.py
   - reconstructed/functions/*.py
   - reconstructed/README.md
5. Include comments explaining which blocks are confident and which are guessed.
6. Do not claim exact original source unless verified.
