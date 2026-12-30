# Miniature camera lens, 5 elements, 4.251 mm, f/2

- lens: US10670846B2/table-4
- source: US10670846B2
- example: Table 4, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.251
- f_number: 2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by YOUNG OPTICS INC. from the patent "Optical lens". It has 5 elements and 8
aspheric surfaces. The focal length is 4.251 mm at f/2.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- F-number 2 (focal length divided by entrance pupil diameter).
- Field: image heights up to 7.54.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -32.46 | 0.7 | 1.53 / 55.75 | element 1, asphere |
| 2 | 3.22 | 2.5 | air | asphere |
| 3 | -16.90 | 4.24 | 1.64 / 23.97 | element 2, asphere |
| 4 | -7.07 | 1.45 | air | asphere |
| 5 | infinity | 0.71 | air | stop |
| 6 | 8.51 | 1.82 | 1.53 / 55.75 | element 3, asphere |
| 7 | -10.73 | 0.1 | air | asphere |
| 8 | -42.05 | 0.7 | 1.64 / 23.97 | element 4, asphere |
| 9 | 6.25 | 0.2 | air | asphere |
| 10 | 6.59 | 2.86 | 1.44 / 94.95 | element 5 |
| 11 | -5.56 | 6.38 | air |  |
| 12 | infinity | 0.61 | 1.52 / 64.17 | filter or cover glass |
| 13 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | 0 | 7.05E-05 | -2.97E-06 |
| 2 | 0 | 3.92E-04 | 4.84E-05 |
| 3 | 0 | 2.12E-04 | 1.37E-05 |
| 4 | 0 | 1.1E-03 | -9.42E-05 |
| 6 | 0 | 2.6E-03 | 5.41E-05 |
| 7 | 0 | 2.97E-03 | 2.95E-04 |
| 8 | 0 | 2.34E-04 | 1.16E-04 |
| 9 | 0 | 7.68E-04 | 7.23E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.251 | mm | 0.0572 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.17, 1.535 for 1.53 /
  55.75, 1.635 for 1.64 / 23.97 the focal length is 4.24 mm and the rays meet; with the printed ones
  it is 4.305 mm. These finer indices are those of common plastics and glasses with the same Abbe
  number, our choice.
