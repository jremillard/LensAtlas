# Telephoto lens, 7 elements, 19.05 mm, f/3.16

- lens: US11852896B2/table-1
- source: US11852896B2
- example: Table 1, TABLE-US-00001 in text.md
- type: telephoto lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 19.05
- f_number: 3.16
- half_field_deg: 11.7
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging system and
camera module including the same". It has 7 elements and 10 aspheric surfaces. The focal length is
19.05 mm at f/3.16.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number 3.16 (focal length divided by entrance pupil diameter).
- Half field: 11.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 6.3 | 1.723 / 29.5 | element 1 |
| 2 | infinity | 6.3 | 1.723 / 29.5 | element 2 |
| 3 | infinity | 9 | air |  |
| 4 | 5.23 | 1.875 | 1.537 / 55.7 | element 3, asphere |
| 5 | -11.46 | 0.15 | air | asphere |
| 6 | -22.38 | 0.947 | 1.621 / 26.0 | element 4, asphere |
| 7 | 4.73 | 0.875 | air | asphere |
| 8 | 5.36 | 0.948 | 1.679 / 19.2 | element 5, asphere |
| 9 | 21.00 | 0.1 | air | asphere |
| 10 | 8.92 | 0.861 | 1.621 / 26.0 | element 6, asphere |
| 11 | 3.51 | 2.494 | air | asphere |
| 12 | 4.45 | 1 | 1.547 / 56.1 | element 7, asphere |
| 13 | 5.87 | 5.169 | air | asphere |
| 14 | infinity | 0.21 | 1.519 / 64.2 | filter or cover glass |
| 15 | infinity | 3.818 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -0.67026 | 2.7E-04 | 1E-05 | 0 | 0 |
| 5 | 0 | 7.3E-04 | 0 | 0 | 0 |
| 6 | 0 | -1.57E-03 | 1.1E-04 | 0 | 0 |
| 7 | 0 | -3.64E-03 | 5E-05 | -1E-05 | 0 |
| 8 | 0 | -2.94E-03 | 2E-04 | -1E-05 | 0 |
| 9 | 0 | -2.87E-03 | 3E-04 | -2E-05 | 0 |
| 10 | 0 | -3.01E-03 | -3E-05 | 3E-05 | -1E-05 |
| 11 | 0 | -5.45E-03 | 1.3E-04 | 5E-05 | -1E-05 |
| 12 | 0 | -3.28E-03 | 6E-05 | 1E-05 | 0 |
| 13 | 0 | -1.53E-03 | -2E-05 | 2E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 19.05 | mm | 0.0762 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Field: the patent also prints the image height 4.203 mm.
