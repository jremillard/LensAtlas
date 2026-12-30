# Projection lens, 6 elements, 16.518 mm

- lens: US12298596B2/lens-table-1
- source: US12298596B2
- example: Lens table 1, in text.md
- type: projection lens
- elements: 6
- surfaces: sphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16.518
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A projection lens by SEIKO EPSON CORPORATION from the patent "Optical system and projector". It has
6 elements with spherical surfaces only. The focal length is 16.518 mm.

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
| 2 | 341.23 | 2 | 1.5251 / 56.3 | element 1 |
| 3 | 11.55 | 16.38631 | air | conic, asphere |
| 4 | infinity | 12.004 | air |  |
| 5 | 43.57 | 5.253 | 1.8503 / 32.3 | element 2 |
| 6 | -74.49 | 9.35832 | air |  |
| 7 | infinity | 3.528 | air |  |
| 8 | 1604.82 | 6.883 | 1.4875 / 70.2 | element 3 |
| 9 | -17.39 | 1.104 | 1.8467 / 23.8 | element 4 |
| 10 | 98.09 | 5.554 | air |  |
| 11 | 44.04 | 6.699 | 1.5163 / 64.1 | element 5 |
| 12 | -28.65 | 5.638 | air |  |
| 13 | 58.61 | 5.113 | 1.5251 / 56.3 | element 6 |
| 14 | -66.62 | 5 | air |  |
| 15 | infinity | 0.00019 | air |  |
| 16 | infinity | 25 | 1.5168 / 64.2 |  |
| 17 | infinity | 5.51318 | air |  |
| 18 | infinity | -0.027 | air | to the image |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 3 | -0.639685 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.518 | mm | 0.0661 | printed | lens table of Lens table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
