# Camera lens, 16 elements, 14.36 mm, f/2.89

- lens: US7864453B2/table-4
- source: US7864453B2
- example: TABLE-US-00004 in text.md
- type: camera lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 14.36
- f_number: 2.89
- half_field_deg: 56.42
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Optical system and optical apparatus
including optical system". It has 16 elements and 1 aspheric surface. The focal length is 14.36 mm
at f/2.89, with a half field of 56.42 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 17.
- F-number 2.89 (focal length divided by entrance pupil diameter).
- Half field: 56.42 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 43.774 | 3.31 | 1.77250 / 49.6 | element 1 |
| 2 | 27.504 | 9.72 | air |  |
| 3 | 65.547 | 6.85 | 1.69350 / 53.2 | element 2, asphere |
| 4 | 66.290 | 0.15 | air |  |
| 5 | 36.851 | 2 | 1.77250 / 49.6 | element 3 |
| 6 | 15.830 | 8.23 | air |  |
| 7 | 67.880 | 1.8 | 1.77250 / 49.6 | element 4 |
| 8 | 17.480 | 8.5 | air |  |
| 9 | 48.015 | 2.5 | 1.77250 / 49.6 | element 5 |
| 10 | 15.619 | 8 | 1.78472 / 25.7 | element 6 |
| 11 | -173.302 | 2.51 | air |  |
| 12 | 84.734 | 8 | 1.48749 / 70.2 | element 7 |
| 13 | -12.822 | 1.2 | 1.84666 / 23.9 | element 8 |
| 14 | -17.270 | 3.78 | air |  |
| 15 | -24.481 | 1.5 | 1.88300 / 40.8 | element 9 |
| 16 | -37.533 | 1 | air |  |
| 17 | infinity | 1.03 | air | stop |
| 18 | 35.425 | 9 | 1.48749 / 70.2 | element 10 |
| 19 | -20.000 | 1.5 | 1.88300 / 40.8 | element 11 |
| 20 | 56.190 | 0.78 | air |  |
| 21 | -150.273 | 1.2 | 1.84666 / 23.9 | element 12 |
| 22 | 29.831 | 5.32 | 1.48749 / 70.2 | element 13 |
| 23 | -20.221 | 0.15 | air |  |
| 24 | 79.247 | 2 | 1.69591 / 17.7 | element 14 |
| 25 | -306.350 | 0.2 | 1.58250 / 30.2 | element 15 |
| 26 | 104.129 | 6.23 | 1.67790 / 55.3 | element 16 |
| 27 | -28.878 | 38.52 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 8.26783E-06 | -4.81914E-10 | -2.29564E-12 | 6.89174E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 14.36 | mm | 0.0574 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
