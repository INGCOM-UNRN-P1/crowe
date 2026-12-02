# Changelog

Todos los cambios notables de este proyecto se documentan en este archivo.
Formato basado en [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/);
versiones según [SemVer](https://semver.org/lang/es/).

## [2027-A.0] - 2026-12-02

### Agregado

- **lint**: detectar cambios de layout de structs entre 64 y 32 bits con brett (CRW006) (`3f28549`)
- **ejecucion**: crowe run corre el programa con qemu en cada arquitectura y compara la salida (`ad99555`)

### Cambiado

- **lint**: delegar preprocesador y extracción de chars/macros en yutani.ts_queries (`48b22c3`)
- **cli**: tomar el contrato de línea de comandos y los textos en español de yutani (N-ECO-14) (`1c6ba9d`)

### Corregido

- **cli**: una ruta que no existe es un error de uso (N-ECO-18) (`e8422f0`)

### Documentación

- **readme**: actualizar información de contacto (`e78c908`)
- **readme**: códigos de salida y salida JSON en la referencia generada (N-ECO-09) (`2a589f4`)
- **manual**: instalar desde git y no desde la ruta local del docente (N-ECO-21) (`9835930`)
- **readme**: referencia generada de requisitos por sistema y comandos (N-ECO-09) (`76cf192`)

### Mantenimiento

- **deps**: actualizar pines de dependencias con yutani en INGCOM-UNRN (`9f036e5`)
- **workflows**: actualizar actions a versiones con Node.js 24 (`bad0b03`)
- **deps**: actualizar pin de yutani a 6e42d7ab (`c467367`)
- **deps**: actualizar URL de yutani a INGCOM-UNRN (`7f21f1b`)
- **deps**: agregar brett para layout de structs en ABI de 32 bits (`f1984e3`)
- **mypy**: tipos del paquete sin errores y exigidos en el CI (`9f9ed51`)
- **ruff**: exigir las reglas B (bugbear, sin B008) (`ffd2b93`)
- **deps**: sube yutani a cf49348 (problemas de YAML en español) y alinea fijaciones (`a8cb9c2`)
- **deps**: subir yutani a 31f79c9 (taxonomía común de hallazgos) (`3f83518`)
- **deps**: subir yutani a 4b99a42 (N-ECO-14) (`0e452c1`)

## [0.2.0] - 2026-09-28

Primera versión con registro de cambios; lo anterior está en el historial de git.

### Agregado

- **cli**: cumplir el contrato de línea de comandos de LINEAMIENTOS §3.2 (N-ECO-04) (`eec9baf`)

### Documentación

- agregar el texto de la licencia GPL-3.0-or-later que declara pyproject (N-ECO-06) (`4b9a0e5`)
- incorporar manual de uso integral y referencia tecnica (crowe) (`7205f5c`)

### Mantenimiento

- **calidad**: verificar errores de Python y dependencias vulnerables (N-ECO-08, N-ECO-13) (`e77249d`)
