# Miniature camera lens, 6 elements, 3.988 mm

- lens: US9904037B1/embodiment-1
- source: US9904037B1
- example: Embodiment 1, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.988
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Optical camera lens". It has
6 elements and 12 aspheric surfaces. The focal length is 3.988 mm.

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
| 1 | 1.39181 | 0.595 | 1.5441 / 56.12 | element 1, asphere |
| 2 | 8.70713 | 0.121 | air | asphere |
| 3 | 31.18621 | 0.236 | 1.651 / 21.51 | element 2, asphere |
| 4 | 4.31137 | 0.337 | air | asphere |
| 5 | 7.63674 | 0.281 | 1.5441 / 56.12 | element 3, asphere |
| 6 | -9.443 | 0.483 | air | asphere |
| 7 | -1.66949 | 0.235 | 1.651 / 21.51 | element 4, asphere |
| 8 | -2.38997 | 0.037 | air | asphere |
| 9 | 4.95101 | 0.235 | 1.5441 / 56.12 | element 5, asphere |
| 10 | -3.65731 | 0.288 | air | asphere |
| 11 | -1.67187 | 0.234 | 1.5352 / 56.12 | element 6, asphere |
| 12 | 4.44911 | 0.198 | air | asphere |
| 13 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 14 | infinity | 0.61 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.9763 | 6.8125E-02 | 5.3509E-02 | -2.8436E-01 | 6.7974E-01 | -8.6566E-01 | 5.0416E-01 | -1.1789E-01 |
| 2 | 60.352 | -1.158E-01 | 2.9721E-02 | 2.0963E-01 | -4.7555E-01 | 1.9468E-01 | 1.6465E-01 | -1.1606E-01 |
| 3 | -100.57 | -1.771E-01 | 3.4411E-01 | -1.8582E-01 | -6.1239E-02 | -1.2797E-01 | 4.5831E-01 | -2.4532E-01 |
| 4 | -0.86573 | -1.0705E-01 | 3.1634E-01 | -1.685E-01 | -1.4385E-01 | 2.6882E-01 | -9.3774E-03 | -2.4131E-02 |
| 5 | -30.046 | -8.4453E-02 | 8.9965E-04 | -1.0147E-01 | 1.1206E-01 | -3.8137E-02 | -1.2461E-01 | 1.7265E-03 |
| 6 | 54.292 | -4.9085E-02 | -7.5982E-02 | -1.4729E-01 | 1.7602E-01 | -1.3534E-01 | -6.5899E-03 | -3.1339E-02 |
| 7 | -17.953 | -7.7392E-02 | 8.4726E-02 | -5.176E-01 | 5.3158E-01 | -5.3961E-01 | 3.3681E-01 | -3.3096E-01 |
| 8 | -3.4515 | -1.9555E-02 | -4.772E-02 | 5.7993E-02 | -1.1817E-01 | 6.697E-02 | -4.6385E-02 | 2.7712E-02 |
| 9 | -67.24 | -3.453E-01 | 4.0363E-02 | -5.8367E-03 | -1.0684E-02 | 6.5808E-03 | 7.2685E-03 | -7.8924E-03 |
| 10 | -95.912 | -2.116E-02 | -3.8629E-02 | 2.1828E-02 | -4.5405E-03 | 1.7801E-03 | -6.3744E-04 | -2.5814E-06 |
| 11 | -4.4107 | 5.1014E-02 | -2.1217E-02 | 8.1338E-03 | -8.1091E-04 | -1.6052E-04 | -1.4784E-05 | 1.1016E-05 |
| 12 | -101.24 | -5.6394E-02 | -9.3387E-03 | 6.6704E-03 | -1.5363E-03 | 2.1731E-04 | -2.7629E-05 | 5.3792E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.988 | mm | 0.016 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The F-number is the one the patent names for the invention as a whole, not next to the table.
