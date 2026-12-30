# Miniature camera lens, 4 elements, 4.7 mm

- lens: US7206143B2/example-3-lens-table-15
- source: US7206143B2
- example: Example 3 lens table 15, in text.md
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
imaging system incorporating the same". It has 4 elements and 7 aspheric surfaces. The focal length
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
| 2 | 3.419 | 0.8507 | 1.52542 / 55.7 | element 1, asphere |
| 3 | -6.3823 | 0.321 | air | asphere |
| 4 | -9.4028 | 0.6 | 1.58423 / 30.4 | element 2, asphere |
| 5 | 5.4033 | 0.4938 | air |  |
| 6 | -4.6192 | 0.9402 | 1.52542 / 55.7 | element 3, asphere |
| 7 | -2.3567 | 0.2 | air | asphere |
| 8 | 1.7397 | 0.9358 | 1.52542 / 55.7 | element 4, asphere |
| 9 | 1.4412 | 1.5 | air | asphere |
| 10 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 11 | infinity | 0.3085 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -1.4451 | -1.0037E-02 | 7.4001E-03 | -7.3135E-03 | 0 |
| 3 | 0 | -4.2131E-03 | 3.4938E-03 | 1.3127E-03 | 0 |
| 4 | 28.7894 | -6.9309E-03 | 1.8015E-02 | -7.5585E-04 | 0 |
| 6 | -61.1869 | 3.0584E-02 | -9.0943E-03 | 1.3737E-03 | 0 |
| 7 | -4.7251 | -6.0839E-03 | 4.4494E-04 | 1.5774E-03 | 0 |
| 8 | -2.7375 | -1.7588E-02 | -1.4478E-03 | 7.4705E-04 | -4.888E-05 |
| 9 | -2.7344 | -1.6642E-02 | 4.2423E-04 | 7.9273E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.7 | mm | 0.051 | printed | lens table of Example 3 lens table 15 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
