# OreSpawn Reborn Java - Fase 1

Reconstrucción por fases de la experiencia de minerales y equipo del
OreSpawn clásico para **Minecraft Java 1.21.1 + NeoForge**, escrita desde
cero con código y texturas propios. Proyecto privado en desarrollo.

Versión: `0.1.0-phase1`

## Qué incluye la fase 1 (la base)

- **Menas** con variante de pizarra profunda: amatista, rubí, titanio,
  uranio y sal. Generan de forma natural en el Overworld.
- **Materiales**: amatista, rubí, pepita y lingote de titanio, pepita y
  lingote de uranio, sal y lingote *ultimate*.
- **Bloques de almacenamiento**: amatista, rubí, titanio, uranio, sal y
  ultimate.
- **Herramientas** (espada, pico, hacha, pala y azada) y **armaduras**
  completas de amatista, esmeralda, rubí y ultimate.
- **Recetas** de crafteo, fundición y alto horno para todo lo anterior.
- **Pestaña creativa** propia con todo el contenido de la fase.
- Nombres en español e inglés.

La progresión de fuerza es: amatista < esmeralda < rubí < ultimate.
El lingote ultimate se fabrica combinando titanio, uranio y hierro
(simplificación propia de esta fase).

Dónde buscar cada mena:

| Mena | Zona aproximada |
| --- | --- |
| Sal | Común, entre Y -32 y Y 80 |
| Titanio | Profundo, entre Y -64 y Y 16 |
| Uranio | Profundo, entre Y -64 y Y 0 |
| Amatista | Rara y profunda, entre Y -64 y Y -16 |
| Rubí | Muy rara y profunda, entre Y -64 y Y -24 |

La amatista y la sal se pican con pico de hierro o mejor; el rubí, el
titanio, el uranio y el bloque ultimate necesitan pico de diamante o mejor
(los picos nuevos de esta fase también sirven).

## Instalación en Prism Launcher

1. Crea o usa una instancia de **Minecraft 1.21.1**.
2. Instala **NeoForge 21.1.x** en esa instancia (Prism: *Editar instancia →
   Versión → Instalar cargador de mods → NeoForge*).
3. Copia el archivo `orespawn-reborn-java-0.1.0-phase1.jar` a la carpeta
   `mods` de la instancia (Prism: *Editar instancia → Mods → Añadir archivo*,
   o abre la carpeta de la instancia y pégalo en `mods`).
4. Arranca el juego. En la pantalla de mods debe aparecer
   **OreSpawn Reborn Java - Fase 1**.

No necesitas quitar tus otros mods de la instancia 1.21.1, pero para la
primera prueba es mejor un mundo nuevo.

## Checklist de prueba (mundo nuevo)

- [ ] El juego arranca sin errores y el mod aparece en la lista de mods.
- [ ] En creativo, la pestaña **OreSpawn Reborn Java - Fase 1** muestra
      menas, bloques, materiales, herramientas y armaduras.
- [ ] Equipa cada armadura completa y comprueba que se ve puesta
      (casco, pechera, pantalones y botas).
- [ ] Prueba las espadas y picos: daño, velocidad al picar piedra.
- [ ] En supervivencia o con JEI, revisa recetas: bloque ↔ 9 materiales,
      pepitas ↔ lingote, lingote ultimate, herramientas y armaduras.
- [ ] Funde una mena en horno y en alto horno.
- [ ] Crea un mundo nuevo y baja a una cueva profunda: busca sal cerca de
      la superficie y titanio/uranio/amatista/rubí en lo profundo
      (la pizarra profunda debe dar las variantes de pizarra).
- [ ] Pica menas con Fortuna y con Toque de seda y comprueba los drops:
      gemas de amatista/rubí, pepitas de titanio/uranio, sal en cantidad.

## Limitaciones conocidas de esta fase

- Todavía **no hay** mobs, armas especiales, jefes ni dimensiones:
  eso va en las fases siguientes.
- El rubí genera en vetas profundas normales; la generación especial
  bajo lagos de lava del clásico queda para un refinamiento posterior.
- Las texturas son pixel-art propio generado por código
  (`tools/generate_assets.py`); se pueden pulir más adelante.

## Si algo falla

Pásame el error tal cual y, si el juego se cierra, el archivo
`latest.log` de la carpeta `logs` de la instancia (o el reporte de
`crash-reports`). Con eso lo arreglo en la siguiente entrega.

## Compilar desde el código fuente

Requiere JDK 21. En la carpeta del proyecto:

```
./gradlew build
```

El JAR queda en `build/libs/orespawn-reborn-java-0.1.0-phase1.jar`.
Los assets se pueden regenerar con `python3 tools/generate_assets.py`
(requiere Pillow).
