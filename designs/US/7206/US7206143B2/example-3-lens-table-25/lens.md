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
- half_field_deg: 34
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Olympus Corporation from the patent "Image-formation optical system, and
imaging system incorporating the same". It has 4 elements and 7 aspheric surfaces. The focal length
is 4.7 mm, with a half field of 34 degrees.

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
- Half field: 34 degrees.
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
| 3 | 0 | -0.00033473 | 0.0055328 | 0.0011133 |  |
| 4 | 4.6682 | -0.018046 | 0.059706 | -0.023485 | 0.0088554 |
| 5 | -88.8288 | 0.023469 | -0.015225 | 0.003898 |  |
| 6 | 192.4597 | 0.058402 | -0.028706 | 0.0068722 |  |
| 7 | -0.8885 | 0.021238 | -0.0039995 | 0.0028581 | 0.00011619 |
| 8 | -2.9206 | -0.021761 | -0.0033999 | 0.0012756 | -7.8141e-05 |
| 9 | -2.3084 | -0.039894 | 0.0053319 | -0.00068344 | 5.1655e-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.7 | mm | 0.05 | printed | lens table of Example 3 lens table 25 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Image height in the patent: 3.17 mm.
