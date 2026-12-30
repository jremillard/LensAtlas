# Miniature camera lens, 3 elements, 3.3 mm

- lens: US7301712B2/example-1-lens-table-5
- source: US7301712B2
- example: Example 1 lens table 5, in text.md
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
| 2 | -7.5279 | 1.075 | 1.52542 / 55.78 | element 1, asphere |
| 3 | -0.7163 | 0.101 | air | asphere |
| 4 | -12.1467 | 0.6 | 1.58423 / 30.49 | element 2, asphere |
| 5 | 0.8291 | 0.6439 | air | asphere |
| 6 | 3.4262 | 1.2447 | 1.52542 / 55.78 | element 3, asphere |
| 7 | -3.5308 | 0.5 | air | asphere |
| 8 | infinity | 1 | 1.51633 / 64.1 |  |
| 9 | infinity | 0.3259 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 7.7613 | -2.065E-01 | 2.3824E-01 | -1.1397E+00 | 8.3716E-01 |
| 3 | -2.9922 | -1.918E-01 | -2.0698E-02 | 4.7778E-02 | -7.077E-02 |
| 4 | 0 | 8.5549E-03 | -3.3173E-03 | 2.0235E-02 | -4.9724E-03 |
| 5 | -5.4085 | -9.8822E-03 | 3.8108E-02 | -2.311E-02 | 6.2728E-03 |
| 6 | 0 | -6.0997E-02 | 3.5388E-02 | -9.3482E-03 | 5.1984E-04 |
| 7 | -21.9717 | -3.8938E-02 | 1.7109E-02 | -1.26E-03 | -4.5069E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.3 | mm | 0.051 | printed | lens table of Example 1 lens table 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
