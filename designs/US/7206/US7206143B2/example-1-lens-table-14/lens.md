# Miniature camera lens, 4 elements, 4.7 mm

- lens: US7206143B2/example-1-lens-table-14
- source: US7206143B2
- example: Example 1 lens table 14, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.7
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Olympus Corporation from the patent "Image-formation optical system, and
imaging system incorporating the same". It has 4 elements and 6 aspheric surfaces. The focal length
is 4.7 mm.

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
| 2 | 3.4988 | 0.8016 | 1.60311 / 60.64 | element 1 |
| 3 | -16.9666 | 0.2646 | air |  |
| 4 | -89.0994 | 0.6 | 1.58423 / 30.4 | element 2, asphere |
| 5 | 3.8874 | 0.4089 | air | asphere |
| 6 | -2.8033 | 0.866 | 1.52542 / 55.7 | element 3, asphere |
| 7 | -1.7454 | 0.2 | air | asphere |
| 8 | 1.7817 | 0.8089 | 1.52542 / 55.7 | element 4, asphere |
| 9 | 1.5291 | 2 | air | asphere |
| 10 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 11 | infinity | 0.2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | -3.4699E-02 | -2.3969E-02 | 1.7809E-02 | -3.3719E-03 |
| 5 | 0 | -2.7059E-03 | -1.6898E-02 | -2.2033E-03 | 0 |
| 6 | -1.2818 | 1.2482E-01 | -2.4728E-02 | -4.1675E-03 | 0 |
| 7 | -1.6988 | 2.1086E-02 | 5.0063E-03 | -1.7055E-04 | 1.7757E-04 |
| 8 | -3.5321 | -2.3378E-03 | -4.4544E-03 | 5.1437E-04 | 0 |
| 9 | -3.6929 | -8.4357E-03 | -1.7976E-03 | 1.7871E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.7 | mm | 0.051 | printed | lens table of Example 1 lens table 14 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
