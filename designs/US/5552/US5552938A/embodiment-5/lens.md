# Projection lens, 9 elements, 76.02 mm

- lens: US5552938A/embodiment-5
- source: US5552938A
- example: Embodiment 5, in text.md
- type: projection lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 76.02
- wavelength_um: 0.535
- reading: AI

## Description

A projection lens by Canon Kabushiki Kaisha from the patent "Projection device for projecting an
original image onto a screen". It has 9 elements with spherical surfaces only. The focal length is
76.02 mm. A block of glass with a slanted face stands between the front group and the rest, so that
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
| 1 | 103.747 | 3 | 1.60621 / 60.7 | element 1 |
| 2 | 47.374 | 7 | air |  |
| 3 | 64.533 | 10 | 1.51884 / 64.1 | element 2 |
| 4 | 773.355 | 10 | air |  |
| 5 | infinity | 18 | 1.51884 / 64.1 |  |
| 6 | infinity | 18 | 1.51884 / 64.1 | stop |
| 7 | infinity | 5 | air |  |
| 8 | 68.275 | 8.25 | 1.77735 / 49.6 | element 3 |
| 9 | -241.619 | 0.2 | air |  |
| 10 | 84.802 | 7.63 | 1.77735 / 49.6 | element 4 |
| 11 | -776.696 | 4.98 | air |  |
| 12 | -147.871 | 2 | 1.81499 / 25.4 | element 5 |
| 13 | 44.373 | 13.92 | air |  |
| 14 | -32.869 | 2 | 1.65364 / 33.8 | element 6 |
| 15 | 629.2 | 4.98 | air |  |
| 16 | -70.218 | 8.63 | 1.77735 / 49.6 | element 7 |
| 17 | -37.923 | 0.2 | air |  |
| 18 | -2273.108 | 4.73 | 1.77735 / 49.6 | element 8 |
| 19 | -154.565 | 0.2 | air |  |
| 20 | 83.886 | 10.22 | 1.77735 / 49.6 | element 9 |
| 21 | -304.247 | 4.98 | air |  |
| 22 | infinity | 56 | 1.51884 / 64.1 |  |
| 23 | infinity | 2.006379 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 76.01955 | mm | 0.3 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Wavelength: not printed. The glasses are those of embodiments 1 to 4 (1.51633, 1.60311, 1.77250),
  whose indices are at the d line. The numbers here are higher, as they are for green light of about
  535 nm.
- F-number and field: the patent leaves both places empty for this embodiment. Embodiments 1 to 4
  have F/2.
- The table was read by an AI from the text of the patent and traced before it was taken.
- The indices are those of embodiment 6. The Abbe number of the lens at surface 8 is printed with a
  wrong index (ν6 for ν5).
