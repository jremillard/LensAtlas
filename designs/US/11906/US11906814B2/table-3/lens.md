# Camera lens, 7 elements, 7.71 mm, f/2.8

- lens: US11906814B2/table-3
- source: US11906814B2
- example: Table 3, TABLE-US-00003 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.71
- f_number: 2.8
- half_field_deg: 30
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by JIANGXI LIANCHUANG ELECTRONIC CO., LTD. from the patent "Prime lens module,
in-vehicle camera system, and camera module". It has 7 elements and 2 aspheric surfaces. The focal
length is 7.71 mm at f/2.8, with a half field of 30 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- F-number 2.8 (focal length divided by entrance pupil diameter).
- Half field: 30 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.40 | 1 | 1.67 / 47.20 | element 1 |
| 2 | 4.92 | 6.39 | air |  |
| 3 | -6.31 | 0.8 | 1.69 / 31.16 | element 2 |
| 4 | 100.00 | 2.94 | 1.74 / 44.90 | element 3 |
| 5 | -7.97 | 0.1 | air |  |
| 6 | infinity | 0.1 | air | stop |
| 7 | 10.44 | 2.1 | 1.72 / 47.92 | element 4 |
| 8 | -48.88 | 2.61 | air |  |
| 9 | 10.34 | 4 | 1.50 / 81.61 | element 5 |
| 10 | -6.78 | 0.8 | 1.78 / 25.72 | element 6 |
| 11 | 15.30 | 1.88 | air |  |
| 12 | -100.00 | 1.8 | 1.81 / 41.00 | element 7, asphere |
| 13 | -12.57 | 1 | air | asphere |
| 14 | infinity | 0.7 | 1.52 / 64.21 | filter or cover glass |
| 15 | infinity | 3.78 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | 28.22 | 1.69E-03 | -5.5E-06 | 9.682E-07 | 4.12E-08 |
| 13 | -22.54 | 1.09E-03 | 7.34E-05 | -2.45E-06 | 9.66E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.71 | mm | 0.0308 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals, so the focal length that follows from the table
  (7.709 mm) can differ a little from the printed one.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, 5,
  none, 6, 7, 9, 10, 11, 12, 13, 14, 15.
