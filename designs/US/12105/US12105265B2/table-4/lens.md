# Camera lens, 7 elements, 2.715 mm, f/1.83

- lens: US12105265B2/table-4
- source: US12105265B2
- example: Table 4, TABLE-US-00004 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.715
- f_number: 1.83
- half_field_deg: 97.4
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by AAC Optics (Nanning) Co., Ltd. from the patent "Camera optical lens". It has 7
elements and 4 aspheric surfaces. The focal length is 2.715 mm at f/1.83, with a half field of 97.4
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- F-number 1.83 (focal length divided by entrance pupil diameter).
- Half field: 97.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.14014 | 1.2 | 1.6510 / 56.24 | element 1 |
| 2 | 7.69289 | 5.403 | air |  |
| 3 | -7.95251 | 1.193 | 1.5831 / 59.37 | element 2, asphere |
| 4 | -9.32706 | 0.18 | air | asphere |
| 5 | -25.98132 | 1.367 | 1.6180 / 63.32 | element 3 |
| 6 | 5.00627 | 1.22 | air |  |
| 7 | 46.46123 | 4.237 | 1.8081 / 22.76 | element 4 |
| 8 | -11.65932 | 1.595 | air |  |
| 9 | infinity | 1.485 | air | stop |
| 10 | 7.92902 | 1.563 | 1.9591 / 17.47 | element 5 |
| 11 | 4.48000 | 5.37 | 1.5952 / 67.74 | element 6 |
| 12 | -6.70364 | 0.278 | air |  |
| 13 | 5.61157 | 2.881 | 1.5831 / 59.37 | element 7, asphere |
| 14 | 7.20542 | 1.702 | air | asphere |
| 15 | infinity | 0.4 | 1.5168 / 64.20 | filter or cover glass |
| 16 | infinity | 0.885 | air |  |
| 17 | infinity | 0.5 | 1.5168 / 64.20 | filter or cover glass |
| 18 | infinity | 0.55 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | 2.476534E-03 | -3.47923E-05 | 2.98606E-07 | 1.12234E-09 | 1.48213E-13 |
| 4 | 0 | 2.630396E-03 | -2.71588E-05 | 7.82635E-08 | -1.37385E-08 | 5.80338E-10 |
| 13 | 0.18899425 | -8.12486E-04 | -2.48528E-05 | -1.09049E-06 | -6.10161E-09 | -1.15192E-10 |
| 14 | 1.3280726 | -1.31042E-05 | -4.92592E-05 | -1.94446E-06 | -1.001E-07 | 5.68493E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.715 | mm | 0.0109 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, 5, 6,
  7, 8, none, 9, 10, 11, 12, 13, 14, 15, 16, 17.
