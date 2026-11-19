"""Detección de cambios de layout de structs entre 64 y 32 bits vía brett (CRW006)."""

from pathlib import Path

from crowe.core.portability_linter import lint_file_portability


def test_struct_cambia_entre_64_y_32_bits(tmp_path: Path) -> None:
    archivo = tmp_path / "registro.c"
    archivo.write_text(
        "struct Registro {\n"
        "    int id;\n"
        "    long marca;\n"
        "};\n",
        encoding="utf-8",
    )
    hallazgos = lint_file_portability(archivo)
    crw006 = [h for h in hallazgos if h.code == "CRW006"]
    assert len(crw006) == 1
    assert crw006[0].severity == "INFO"
    assert "x86_64: 16 B" in crw006[0].message
    assert "i386: 8 B" in crw006[0].message


def test_struct_ancho_fijo_no_emite_crw006(tmp_path: Path) -> None:
    archivo = tmp_path / "punto.c"
    archivo.write_text(
        "#include <stdint.h>\n"
        "struct Punto {\n"
        "    int32_t x;\n"
        "    int32_t y;\n"
        "};\n",
        encoding="utf-8",
    )
    hallazgos = lint_file_portability(archivo)
    assert not any(h.code == "CRW006" for h in hallazgos)
