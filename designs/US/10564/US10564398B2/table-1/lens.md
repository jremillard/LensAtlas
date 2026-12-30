# Miniature camera lens, 6 elements, 2 mm

- lens: US10564398B2/table-1
- source: US10564398B2
- example: Table 1, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Rays Optics Inc. from the patent "Lens and manufacturing method thereof".
It has 6 elements and 10 aspheric surfaces. The focal length is 2 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.1 behind surface 6, the middle of the space.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -20.4 | 1.1 | 1.53 / 55.4 | element 1, asphere |
| 2 | 2.8 | 2.2 | air | asphere |
| 3 | -3 | 0.5 | 1.53 / 55.4 | element 2, asphere |
| 4 | -48.6 | 0.2 | air | asphere |
| 5 | 5.7 | 2.3 | 1.66 / 20.4 | element 3, asphere |
| 6 | 86.4 | 0.2 | air | asphere |
| 7 | infinity | 0.9 | air | stop |
| 8 | 5.2 | 1.6 | 1.53 / 55.4 | element 4, asphere |
| 9 | -2.4 | 0.1 | air | asphere |
| 10 | -4.5 | 0.5 | 1.66 / 20.4 | element 5, asphere |
| 11 | 10 | 0.2 | air | asphere |
| 12 | 7.1 | 1.7 | 1.7 / 55.5 | element 6 |
| 13 | -5.6 | 0.6 | air |  |
| 14 | infinity | 0.2 | 1.52 / 64.1 |  |
| 15 | infinity | 3.2 | air |  |
| 16 | infinity | 0.4 | 1.52 / 64.1 |  |
| 17 | infinity | 0.1 | air |  |
| 18 | infinity | -0.045668 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 4.2E-03 | -1.8E-04 | 4.9E-06 | -7.4E-08 | 5E-10 |
| 2 | 0 | -2.4E-03 | -4.6E-05 | 2E-04 | -2.9E-05 | -1.2E-06 |
| 3 | 0 | 4.3E-02 | -8.3E-03 | 1.3E-03 | -1.1E-04 | 4.7E-06 |
| 4 | 0 | 6.6E-02 | -1.8E-02 | 5E-03 | -2.8E-05 | -1.8E-04 |
| 5 | 0 | 1.4E-02 | -1.2E-02 | 6.3E-03 | -1.2E-03 | 7E-06 |
| 6 | 0 | -2.3E-04 | 2.1E-03 | 0 | 0 | 0 |
| 8 | 0 | -6.6E-03 | 2E-04 | 0 | 0 | 0 |
| 9 | 0 | 9.4E-03 | 3E-03 | -1.1E-03 | 1.9E-04 | 0 |
| 10 | 0 | 1.1E-02 | 1.2E-03 | -1.2E-03 | 1.6E-04 | 0 |
| 11 | 0 | 1.3E-02 | -1.2E-03 | -1.2E-04 | 2.4E-05 | -3.2E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2 | mm | 0.051 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
