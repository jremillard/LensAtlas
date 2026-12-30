# Projection lens, 6 elements, 16.519 mm

- lens: US12298596B2/lens-table-6
- source: US12298596B2
- example: Lens table 6, in text.md
- type: projection lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16.519
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A projection lens by SEIKO EPSON CORPORATION from the patent "Optical system and projector". It has
6 elements and 4 aspheric surfaces. The focal length is 16.519 mm.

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
| 2 | 175.13 | 3.5 | 1.5251 / 56.3 | element 1, asphere |
| 3 | 11.55 | 16.91831 | air | asphere |
| 4 | infinity | 12.536 | air |  |
| 5 | 37.17 | 6.022 | 1.8503 / 32.3 | element 2 |
| 6 | -106.01 | 6.02532 | air |  |
| 7 | infinity | 3.528 | air |  |
| 8 | 54.85 | 10.211 | 1.4875 / 70.2 | element 3 |
| 9 | -19.14 | 2 | 1.8467 / 23.8 | element 4 |
| 10 | 35.79 | 5.649 | air |  |
| 11 | 43.61 | 7.782 | 1.5163 / 64.1 | element 5 |
| 12 | -27.61 | 0.1 | air |  |
| 13 | 55.06 | 5.78 | 1.5251 / 56.3 | element 6, asphere |
| 14 | -60.09 | 5 | air | asphere |
| 15 | infinity | 0.00019 | air |  |
| 16 | infinity | 24.5 | 1.5168 / 64.2 |  |
| 17 | infinity | 5.84218 | air |  |
| 18 | infinity | -0.023 | air | to the image |

Materials are index / Abbe number.

| surface | K | A10 | A12 |
|---|---|---|---|
| 2 | 0 | -4.53054E-12 | -7.66198E-14 |
| 3 | -0.607331 | 2.07723E-10 | -2.15824E-12 |
| 13 | 0 | 1.56133E-11 | -1.09577E-13 |
| 14 | 0 | 1.88509E-11 | -9.24268E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.519 | mm | 0.0661 | printed | lens table of Lens table 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
