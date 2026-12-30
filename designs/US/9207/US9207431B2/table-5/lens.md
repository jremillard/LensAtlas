# Miniature camera lens, 6 elements, 7.04 mm, f/2.07

- lens: US9207431B2/table-5
- source: US9207431B2
- example: Table 5, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.04
- f_number: 2.07
- half_field_deg: 33.07
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electronics Co., Ltd. from the patent "Imaging lens system and
electronic apparatus employing the same". It has 6 elements and 9 aspheric surfaces. The focal
length is 7.04 mm at f/2.07, with a half field of 33.07 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number 2.07 (focal length divided by entrance pupil diameter).
- Half field: 33.07 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.666 | 1.1 | 1.544 / 56.1 | element 1, asphere |
| 2 | -10.298 | 0.03 | air | asphere |
| 3 | 4.515 | 0.68 | 1.643 / 22.4 | element 2, asphere |
| 4 | 2.297 | 0.7 | air | asphere |
| 5 | -11.064 | 0.8 | 1.531 / 55.75 | element 3, asphere |
| 6 | -4.64 | 0.03 | air | asphere |
| 7 | -4.646 | 0.5 | 1.643 / 22.4 | element 4 |
| 8 | -7.744 | 0.74 | air |  |
| 9 | -4.033 | 1.48 | 1.544 / 56.1 | element 5 |
| 10 | -1.568 | 0.03 | air | asphere |
| 11 | 11.637 | 1.19 | 1.531 / 55.75 | element 6, asphere |
| 12 | 1.719 | 1 | air | asphere |
| 13 | infinity | 0.3 | 1.517 / 64.2 | filter or cover glass |
| 14 | infinity | 0.9 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -0.01632 | -1.85E-03 | -3.72E-05 | -5.25E-04 | 1.43E-04 | -4.2E-05 | 7.06E-07 |
| 2 | -57.1935 | 3.91E-03 | -2.23E-03 | -5.05E-04 | 8.17E-05 | 1.06E-05 | -5.64E-06 |
| 3 | 2.28203 | -9.25E-03 | 3.53E-03 | -1.71E-03 | 2.34E-04 | -7.32E-07 | 0 |
| 4 | -0.49077 | -2.11E-02 | 6.46E-03 | 1.47E-03 | -1.67E-03 | 3.76E-04 | 0 |
| 5 | -1 | -1.35E-02 | 1.03E-03 | -1.45E-03 | 8.38E-04 | -3.21E-04 | 5.21E-05 |
| 6 | -1 | -7.84E-03 | 2E-03 | -1.57E-03 | 4.59E-04 | -8.34E-05 | 5.31E-06 |
| 10 | -3.56857 | -1.92E-02 | 3.49E-03 | -5.77E-04 | 6.55E-05 | -2.13E-06 | -8.28E-08 |
| 11 | -1 | -7.57E-03 | 5.93E-04 | 5.32E-06 | -2.43E-06 | 1.13E-07 | -1.82E-09 |
| 12 | -6.47103 | -8.72E-03 | 9.6E-04 | -9.72E-05 | 5.67E-06 | -1.53E-07 | 1.43E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.04 | mm | 0.0282 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
