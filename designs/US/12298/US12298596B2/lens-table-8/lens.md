# Projection lens, 6 elements, 16.553 mm

- lens: US12298596B2/lens-table-8
- source: US12298596B2
- example: Lens table 8, in text.md
- type: projection lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16.553
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A projection lens by SEIKO EPSON CORPORATION from the patent "Optical system and projector". It has
6 elements and 4 aspheric surfaces. The focal length is 16.553 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air |  |
| 2 | 78.04 | 2 | 1.5251 / 56.3 | element 1, asphere |
| 3 | 11.73 | 20.31931 | air | asphere |
| 4 | infinity | 15.937 | air |  |
| 5 | 33.96 | 5.529 | 1.8503 / 32.3 | element 2 |
| 6 | -140.31 | 6.89032 | air |  |
| 7 | infinity | 3.528 | air |  |
| 8 | 41.35 | 7.729 | 1.4875 / 70.2 | element 3 |
| 9 | -18.55 | 0.8 | 1.8467 / 23.8 | element 4 |
| 10 | 29.1 | 8.199 | air |  |
| 11 | 39.79 | 7.359 | 1.5163 / 64.1 | element 5 |
| 12 | -25.28 | 0.1 | air |  |
| 13 | 27.05 | 3 | 1.5251 / 56.3 | element 6, asphere |
| 14 | 67.54 | 5 | air | asphere |
| 15 | infinity | 0.00019 | air |  |
| 16 | infinity | 26 | 1.5168 / 64.2 |  |
| 17 | infinity | 4.83918 | air |  |
| 18 | infinity | -0.009 | air | to the image |

Materials are index / Abbe number.

| surface | K | A12 |
|---|---|---|
| 2 | 0 | -8.11815E-14 |
| 3 | -0.584539 | -2.22201E-12 |
| 13 | 0 | -1.20755E-13 |
| 14 | 0 | -1.02251E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.553 | mm | 0.0662 | printed | lens table of Lens table 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
