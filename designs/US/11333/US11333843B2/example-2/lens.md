# Miniature camera lens, 4 elements, 1.18 mm, f/2.07

- lens: US11333843B2/example-2
- source: US11333843B2
- example: Example 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.18
- f_number: 2.07
- half_field_deg: 35.72
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by NEWMAX TECHNOLOGY CO., LTD. from the patent "Four-piece dual waveband
optical lens system". It has 4 elements and 8 aspheric surfaces. The focal length is 1.18 mm at
f/2.07, with a half field of 35.72 degrees.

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
- Half field: 35.72 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.006 | air | stop |
| 2 | 1.008 | 0.305 | 1.54 / 56 | element 1, asphere |
| 3 | -0.916 | 0.121 | air | asphere |
| 4 | -0.345 | 0.155 | 1.64 / 22.46 | element 2, asphere |
| 5 | -0.614 | 0.03 | air | asphere |
| 6 | -3.996 | 0.199 | 1.54 / 56 | element 3, asphere |
| 7 | -0.526 | 0.028 | air | asphere |
| 8 | 0.720 | 0.155 | 1.64 / 22.46 | element 4, asphere |
| 9 | 0.376 | 0.362 | air | asphere |
| 10 | infinity | 0.21 | 1.52 / 64.2 | filter or cover glass |
| 11 | infinity | 0.127 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -21.027 | 1.2981E+00 | -2.8632E+01 | 2.7393E+02 | -5.2229E+03 | 4.3651E+04 | -2.0401E+05 | 0 |
| 3 | 2.7762 | -3.2661E+00 | 3.1504E+01 | -7.4745E+02 | 8.5224E+03 | -4.9381E+04 | 1.0929E+05 | 0 |
| 4 | -0.62733 | -3.2723E+00 | 1.0508E+02 | -1.2242E+03 | 9.8226E+03 | -4.6111E+04 | 9.6282E+04 | 0 |
| 5 | 0.13085 | -4.1811E+00 | 8.9194E+01 | -9.075E+02 | 5.5397E+03 | -1.912E+04 | 2.7411E+04 | 0 |
| 6 | 82.408 | 2.08E+00 | -1.1654E+01 | 1.0495E+02 | -2.9093E+03 | 3.0098E+04 | -1.3987E+05 | 2.4876E+05 |
| 7 | -9.6359 | 4.1197E+00 | -6.3048E+01 | 5.8384E+02 | -3.2073E+03 | 8.1579E+03 | -2.041E+03 | -1.5524E+04 |
| 8 | -9.3563 | -1.7106E-01 | -6.061E+01 | 6.021E+02 | -3.0614E+03 | 7.4214E+03 | -6.5485E+03 | 0 |
| 9 | -4.601 | -3.4598E+00 | 1.1981E+01 | -2.9286E+01 | 2.135E+01 | 4.3158E+01 | -6.8022E+01 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.18 | mm | 0.0238 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.544 for 1.54 / 56,
  1.643 for 1.64 / 22.46 the focal length is 1.184 mm and the rays meet; with the printed ones it is
  1.198 mm. These finer indices are those of common plastics and glasses with the same Abbe number,
  our choice.
