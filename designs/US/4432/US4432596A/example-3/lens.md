# Infrared telescope, 6 elements, 6x

- lens: US4432596A/example-3
- source: US4432596A
- example: Example 3 in text.md
- type: infrared telescope
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 3.5
- reading: AI

## Description

A telescope for heat cameras by Barr and Stroud (Pilkington). Parallel light goes in and comes out,
and the exit pupil lies on the scanner behind it. This one is for the range from 3 to 5.5 µm: five
lenses of silicon and one of germanium.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 3.5 to 4 µm.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter 60.
- Half field: 6 degrees.
- Image plane: none, the light leaves nearly parallel.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 71.5668 | 3.7446 | 3.4284 | element 1 |
| 2 | 57.2219 | 5.5898 | air |  |
| 3 | 68.8225 | 6 | 4.0244 | element 2 |
| 4 | 97.2005 | 75.8214 | air |  |
| 5 | 273.4474 | 6.35 | 3.4284 | element 3 |
| 6 | -4597.7524 | 36.7173 | air |  |
| 7 | -43.1559 | 6.8 | 3.4284 | element 4 |
| 8 | -103.7221 | 2.6457 | air |  |
| 9 | -55.3904 | 13.8148 | 3.4284 | element 5 |
| 10 | -36.5331 | 0.25 | air |  |
| 11 | 25.0986 | 4.5 | 3.4284 | element 6 |
| 12 | 30.4513 | 0 | air |  |

Materials are the refractive index. The patent prints no Abbe numbers.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma | angular magnification, absolute value | small angles | 6 |  | 0.36 | printed | Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed magnification is called nominal. The table gives 5.69 times, and the light leaves
  parallel within 0.8 dioptres.
- The index of silicon is printed in the text behind the examples: 3.4284 at 3.5 µm. For germanium
  the patent only prints the index at 10.6 µm; 4.0244, its known index near 4 µm, is used here.
- Stop: the exit pupil lies behind the last lens. Its distance is not printed.
- The patent prints an exit pupil of 10 mm (nominal) and a field of ± 36 degrees on the side of the
  scanner. Here both are given for the front side, with the printed magnification.
- The table was read by an AI from the text of the patent and traced before it was taken.
