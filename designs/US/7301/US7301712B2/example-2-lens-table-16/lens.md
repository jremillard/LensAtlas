# Miniature camera lens, 3 elements, 3.3 mm

- lens: US7301712B2/example-2-lens-table-16
- source: US7301712B2
- example: Example 2 lens table 16, in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.3
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Olympus Corporation from the patent "Image-formation optical system, and
imaging system incorporating the same". It has 3 elements and 6 aspheric surfaces. The focal length
is 3.3 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.15 | air | stop |
| 2 | -11.2515 | 1.0585 | 1.52542 / 55.78 | element 1, asphere |
| 3 | -0.7488 | 0.1029 | air | asphere |
| 4 | -10.6642 | 0.6 | 1.58423 / 30.49 | element 2, asphere |
| 5 | 0.8605 | 0.6195 | air | asphere |
| 6 | 4.8797 | 1.1406 | 1.6516 / 58.5 | element 3, asphere |
| 7 | -3.7876 | 0.5 | air | asphere |
| 8 | infinity | 1 | 1.51633 / 64.1 |  |
| 9 | infinity | 0.469 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 2.0583 | -1.983E-01 | 1.8892E-01 | -9.9116E-01 | 7.9724E-01 |
| 3 | -3.0167 | -1.8704E-01 | -3.0791E-02 | 8.4573E-02 | -9.181E-02 |
| 4 | 0 | -2.2863E-02 | 5.3472E-02 | 2.1013E-03 | -1.1119E-02 |
| 5 | -5.5091 | -5.6563E-03 | 3.3297E-02 | -6.8881E-03 | -1.794E-03 |
| 6 | 0 | -4.485E-02 | 2.5395E-02 | -7.4272E-03 | 6.7279E-04 |
| 7 | -21.8659 | -3.2435E-02 | 1.3768E-02 | -2.4795E-03 | -8.244E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.3 | mm | 0.051 | printed | lens table of Example 2 lens table 16 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
