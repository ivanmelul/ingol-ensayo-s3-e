# Propuesta: lista de tareas por línea de comandos (proyecto de ensayo de INGOL para equipos)

Fuentes: `[P1]` a `[P7]` (preguntas de abajo). Lo que no tiene fuente dice `[supuesto]`. No hay material crudo.

## 1. El pedido

Una lista de tareas para la terminal, para anotar lo que hay que hacer y tacharlo. Pidió: Ivan Melul. [P1]
El proyecto existe para ensayar INGOL con dos desarrolladores en paralelo, no por el producto. [supuesto]

## 2. La solución

Un programa en Python con tres comandos: `agregar "texto"`, `listar`, `completar N`. Para una sola persona, sin cuentas ni red. [P2][P3]
Dos partes con una interfaz entre ellas: el almacenamiento (`alpha`) y los comandos (`beta`), que lo usan por la interfaz `alpha-api`. [supuesto: la partición sirve al ensayo]

## 3. Entregables y plazos

| Entregable | Orden y tamaño | Fuente |
|---|---|---|
| Interfaz `alpha-api` (contrato del almacenamiento) | 1.º, chico | [supuesto] |
| Almacenamiento en `services/alpha` | 2.º, chico | [P5] |
| Comandos en `services/beta` | 3.º, chico, después del almacenamiento | [P3] |

## 4. Herramientas y datos

- Con qué se hace: Python y su biblioteca estándar, sin dependencias. [P7][supuesto: Python]
- Datos: un archivo `tareas.json` en la carpeta donde se corre; si no existe, se empieza con la lista vacía y se crea al guardar. [P5]
- Efectos externos: ninguno. [P7]

| Efecto | Detalle | Fuente |
|---|---|---|
| Lectura por la red | ninguna | [P7] |
| Proveedor de modelo | ninguno | [P7] |
| Clave | ninguna | [P7] |
| Tope de gasto por corrida | no aplica, no hay gasto | [P7] |

## 5. Plan

| # | Trabajo | Superficies | `ingol work lane` |
|---|---|---|---|
| 1 | Contrato del almacenamiento | `interfaces/alpha-api/**` | estándar, revisión independiente |
| 2 | Almacenamiento | `services/alpha/**` | estándar, revisión independiente |
| 3 | Comandos | `services/beta/**` | estándar, revisión independiente |

## 6. Riesgos y supuestos

- [supuesto] Las dos partes se pueden construir por separado contra la interfaz.
- [supuesto] Python, por lo que ya usan los kits de INGOL.

## 7. Fuera de alcance

- Avisos, recordatorios, procesos en segundo plano. [P3]
- Cuentas, sesión, red, varios usuarios. [P2][P7]
- Borrar tareas. [supuesto: no se pidió; el número de una tarea no se reasigna, [P6]]

## 8. Qué falta del cliente

- Ninguna pregunta abierta.

## 9. Nivel y zonas

- Nivel 2 (equipo chico): hay dos desarrolladores. [supuesto]
- Zonas: ninguna sensible.
- Rutas sensibles: ninguna; no hay accesos, datos personales, pagos, red ni modelos. [P7]

## 10. Opciones

Una decisión técnica: dónde guardar las tareas.

- **Archivo `tareas.json` (recomendada).** Cero instalación, se puede abrir y leer. Si después se quiere otra cosa, solo cambia `alpha`: los comandos no se enteran porque hablan con la interfaz.
  <details><summary>Detalle técnico</summary>Pieza única `alpha` con `cargar()` y `guardar()` sobre un JSON `{"siguiente": N, "tareas": [{"id", "texto", "hecha"}]}`; `siguiente` evita reasignar números. Escritura a archivo temporal y renombre, para no dejar un archivo roto si el proceso se corta. No resiste dos procesos escribiendo a la vez: fuera de alcance para un usuario.</details>
- **Base SQLite.** Más robusta ante escrituras simultáneas, pero suma una pieza que no se necesita. [supuesto]

## 11. Costo y límite

- Construir: tres trabajos chicos. Mantener: nada recurrente.
- Gasto externo: ninguno. [P7]

## 12. Proveedores de modelo

Ninguno.

## 13. Especialistas

Ninguno.

## Preguntas y respuestas

Las respuestas son confirmaciones de una sugerencia del agente; entre paréntesis, las palabras de quien contestó.

| # | Pregunta | Respuesta |
|---|---|---|
| P1 | ¿Qué problema resuelve? | Una lista de tareas por línea de comandos (`agregar`, `listar`, `completar`), partida en almacenamiento y comandos («dale si») |
| P2 | ¿Para quién? | Una sola persona técnica en una terminal, sin cuentas, sesión ni red («dale») |
| P3 | ¿Qué recibe y cuándo? | `agregar "texto"` guarda y muestra el número; `listar` muestra número y estado; `completar N` marca hecha; sin avisos ni segundo plano («dale») |
| P4 | ¿Cómo se sabe que sirve? | (1) tras `agregar "comprar pan"`, `listar` muestra «1. [ ] comprar pan»; (2) tras `completar 1`, «1. [x] comprar pan»; (3) `completar 99` sin esa tarea dice «no existe la tarea 99», sale con error y no cambia lo guardado; cada parte con sus pruebas («si») |
| P5 | ¿Qué datos hay? | Un archivo local `tareas.json`; lista vacía si no existe («esta ok») |
| P6 | ¿Qué no puede pasar? | Perder tareas guardadas cuando un comando falla; aceptar texto vacío; repetir o reasignar números («esta ok») |
| P7 | ¿Qué usa de afuera? | «nada»: sin red, servicios pagos ni modelos; solo Python y su biblioteca estándar (la respuesta «nada» no cubrió el lenguaje: Python es un supuesto) |

## Aprobación

Aprobada. Nada se construyó antes.

- Quién: Ivan Melul (`ivanmelul`)
- Fecha: 2026-12-02
- Sus palabras: «dale, la apruebo»
