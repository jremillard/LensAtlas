# Miniature camera lens, 4 elements, 4.7 mm

- lens: US7206143B2/example-8-lens-table-20
- source: US7206143B2
- example: Example 8 lens table 20, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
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
imaging system incorporating the same". It has 4 elements and 8 aspheric surfaces. The focal length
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
| 2 | 8.3641 | 1.283 | 1.51291 / 67.78 | element 1, asphere |
| 3 | -2.2018 | 0.6575 | air | asphere |
| 4 | -1.9227 | 0.6 | 1.58423 / 30.4 | element 2, asphere |
| 5 | -12.2576 | 0.3774 | air | asphere |
| 6 | -2.4809 | 0.9537 | 1.52542 / 55.7 | element 3, asphere |
| 7 | -1.7016 | 0.2 | air | asphere |
| 8 | 1.7817 | 0.9584 | 1.52542 / 55.7 | element 4, asphere |
| 9 | 1.5158 | 1.5 | air | asphere |
| 10 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 11 | infinity | 0.425 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -45.2051 | -2.3064E-02 | -8.3597E-03 | -6.078E-03 | 0 |
| 3 | 0 | -2.3436E-02 | 1.2593E-03 | -3.2496E-04 | 0 |
| 4 | 0.2908 | -1.5249E-02 | 2.3548E-02 | 2.2143E-03 | 0 |
| 5 | 0 | 6.8533E-03 | -3.3852E-03 | -1.4124E-03 | 0 |
| 6 | -14.2402 | 1.3445E-02 | -2.4238E-03 | -1.3253E-03 | 0 |
| 7 | -1.5908 | 2.1994E-03 | -2.3496E-03 | 1.5856E-03 | 0 |
| 8 | -3.1048 | -1.2865E-02 | -1.4132E-03 | 4.4014E-04 | -2.1379E-05 |
| 9 | -3.2141 | -1.4652E-02 | -2.8983E-04 | 1.0829E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.7 | mm | 0.051 | printed | lens table of Example 8 lens table 20 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
