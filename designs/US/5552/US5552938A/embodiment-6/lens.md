# Projection lens, 9 elements, 75.11 mm

- lens: US5552938A/embodiment-6
- source: US5552938A
- example: Embodiment 6, in text.md
- type: projection lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 75.11
- wavelength_um: 0.535
- reading: program

## Description

A projection lens by Canon Kabushiki Kaisha from the patent "Projection device for projecting an
original image onto a screen". It has 9 elements with spherical surfaces only. The focal length is
75.11 mm. A block of glass with a slanted face stands between the front group and the rest, so that
the lamp light can enter there and go through the rear group to the liquid crystal panels.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index is at about 535 nm (green), see the notes. The Abbe number is that of the d line.

## System

- Object at infinity.
- Stop: surface 6.
- F-number: not given in the text. No expected value depends on it. Use F/2 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 233.984 | 3 | 1.51884 / 64.1 | element 1 |
| 2 | 48.513 | 7 | air |  |
| 3 | 66.115 | 10 | 1.60621 / 60.7 | element 2 |
| 4 | -1485.5 | 10 | air |  |
| 5 | infinity | 18 | 1.51884 / 64.1 |  |
| 6 | infinity | 18 | 1.51884 / 64.1 | stop |
| 7 | infinity | 5 | air |  |
| 8 | 72.835 | 8.25 | 1.77735 / 49.6 | element 3 |
| 9 | -363.45 | 0.2 | air |  |
| 10 | 82.338 | 7.63 | 1.77735 / 49.6 | element 4 |
| 11 | -790.3 | 4.86 | air |  |
| 12 | -202.748 | 2 | 1.81499 / 25.4 | element 5 |
| 13 | 43.292 | 13.61 | air |  |
| 14 | -32.656 | 2 | 1.65364 / 33.8 | element 6 |
| 15 | 1613.337 | 4.3 | air |  |
| 16 | -70.069 | 9.67 | 1.77735 / 49.6 | element 7 |
| 17 | -38.001 | 0.2 | air |  |
| 18 | -694.527 | 4.65 | 1.77735 / 49.6 | element 8 |
| 19 | -138.281 | 0.2 | air |  |
| 20 | 83.705 | 10.3 | 1.77735 / 49.6 | element 9 |
| 21 | -307.197 | 5 | air |  |
| 22 | infinity | 56 | 1.51884 / 64.1 |  |
| 23 | infinity | 1.987202 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 75.10962 | mm | 0.3 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Wavelength: not printed. The glasses are those of embodiments 1 to 4 (1.51633, 1.60311, 1.77250),
  whose indices are at the d line. The numbers here are higher, as they are for green light of about
  535 nm.
- F-number and field: the patent leaves both places empty for this embodiment. Embodiments 1 to 4
  have F/2.
