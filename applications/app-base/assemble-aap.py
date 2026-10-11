from elftools.elf.elffile import ELFFile

exec_path = "applications/app-base/target/xtensa-esp32-none-elf/release/app-base"

with open(exec_path, "rb") as f:
    elf = ELFFile(f)

    symtab = elf.get_section_by_name(".symtab")
    if symtab is None:
        symtab = elf.get_section_by_name(".dynsym")

    if symtab is None:
        raise RuntimeError("No symbol table found")

    symbols = {}
    for sym in symtab.iter_symbols():
        name = sym.name
        if name and sym["st_shndx"] != "SHN_UNDEF":
            symbols[name] = {
                "value": sym["st_value"],
                "size": sym["st_size"],
                "bind": sym.entry["st_info"]["bind"],
                "type": sym.entry["st_info"]["type"],
            }

    for name in ["app_setup", "app_loop"]:
        if name in symbols:
            print(name, hex(symbols[name]["value"]), symbols[name]["size"])