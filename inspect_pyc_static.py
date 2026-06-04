#!/usr/bin/env python3
import dis
import json
import marshal
import types
from pathlib import Path

PYC_PATH = Path("layer3_from_bigconst.pyc")
OUT_DIR = Path("analysis_out")
OUT_DIR.mkdir(exist_ok=True)

def load_pyc(path: Path):
    data = path.read_bytes()
    if len(data) < 16:
        raise ValueError("File too small to be a .pyc")
    return marshal.loads(data[16:])

def walk_code(co, prefix="root"):
    item = {
        "path": prefix,
        "name": co.co_name,
        "filename": co.co_filename,
        "firstlineno": co.co_firstlineno,
        "argcount": co.co_argcount,
        "posonlyargcount": getattr(co, "co_posonlyargcount", 0),
        "kwonlyargcount": co.co_kwonlyargcount,
        "varnames": list(co.co_varnames),
        "names": list(co.co_names),
        "freevars": list(co.co_freevars),
        "cellvars": list(co.co_cellvars),
        "const_count": len(co.co_consts),
    }
    yield item, co
    idx = 0
    for const in co.co_consts:
        if isinstance(const, types.CodeType):
            yield from walk_code(const, f"{prefix}.{idx}:{const.co_name}")
            idx += 1

def main():
    root = load_pyc(PYC_PATH)
    metadata = []
    full_dis = []

    for meta, co in walk_code(root):
        metadata.append(meta)
        full_dis.append("\n" + "=" * 90)
        full_dis.append(f"PATH: {meta['path']}")
        full_dis.append(f"NAME: {co.co_name}")
        full_dis.append(f"FILE: {co.co_filename}")
        full_dis.append(f"LINE: {co.co_firstlineno}")
        full_dis.append(f"NAMES: {co.co_names}")
        full_dis.append(f"VARNAMES: {co.co_varnames}")
        full_dis.append("-" * 90)
        import io
        buf = io.StringIO()
        dis.dis(co, file=buf)
        full_dis.append(buf.getvalue())

    (OUT_DIR / "code_objects_metadata.json").write_text(
        json.dumps(metadata, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    (OUT_DIR / "full_disassembly.txt").write_text(
        "\n".join(full_dis),
        encoding="utf-8",
    )

    names = sorted({m["name"] for m in metadata})
    (OUT_DIR / "function_names.txt").write_text("\n".join(names), encoding="utf-8")

    print(f"code objects: {len(metadata)}")
    print(f"wrote: {OUT_DIR / 'code_objects_metadata.json'}")
    print(f"wrote: {OUT_DIR / 'full_disassembly.txt'}")
    print(f"wrote: {OUT_DIR / 'function_names.txt'}")

if __name__ == "__main__":
    main()
