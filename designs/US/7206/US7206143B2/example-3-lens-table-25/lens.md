# Miniature camera lens, 4 elements, 4.7 mm

- lens: US7206143B2/example-3-lens-table-25
- source: US7206143B2
- example: Example 3 lens table 25, in text.md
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
| 2 | 2.9914 | 0.8699 | 1.60311 / 60.64 | element 1 |
| 3 | -9.5883 | 0.3684 | air | asphere |
| 4 | -3.2245 | 0.6 | 1.57268 / 33.51 | element 2, asphere |
| 5 | 5.3819 | 0.2148 | air | asphere |
| 6 | -24.3563 | 1.0248 | 1.50913 / 56.2 | element 3, asphere |
| 7 | -2.4488 | 0.2 | air | asphere |
| 8 | 1.8353 | 0.852 | 1.50913 / 56.2 | element 4, asphere |
| 9 | 1.6319 | 1.5351 | air | asphere |
| 10 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 11 | infinity | 0.4315 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 4.6682 | -3.3473E-04 | 5.5328E-03 | 1.1133E-03 | 8.8554E-03 |
| 4 | 4.6682 | -1.8046E-02 | 5.9706E-02 | -2.3485E-02 | 8.8554E-03 |
| 5 | -88.8288 | 2.3469E-02 | -1.5225E-02 | 3.898E-03 | 1.1619E-04 |
| 6 | 192.4597 | 5.8402E-02 | -2.8706E-02 | 6.8722E-03 | 1.1619E-04 |
| 7 | -0.8885 | 2.1238E-02 | -3.9995E-03 | 2.8581E-03 | 1.1619E-04 |
| 8 | -2.9206 | -2.1761E-02 | -3.3999E-03 | 1.2756E-03 | -7.8141E-05 |
| 9 | -2.3084 | -3.9894E-02 | 5.3319E-03 | -6.8344E-04 | 5.1655E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.7 | mm | 0.051 | printed | lens table of Example 3 lens table 25 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
