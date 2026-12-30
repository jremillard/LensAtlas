# Camera lens, 7 elements, 19 mm, f/3.26

- lens: US11796760B2/table-1
- source: US11796760B2
- example: Table 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 19
- f_number: 3.26
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging system". It
has 7 elements and 10 aspheric surfaces. The focal length is 19 mm at f/3.26.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number 3.26 (focal length divided by entrance pupil diameter).
- Field: image heights up to 4.2.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air |  |
| 2 | infinity | 6.3 | 1.723 / 29.5 | element 1 |
| 3 | infinity | 6.3 | 1.723 / 29.5 | element 2 |
| 4 | infinity | 9 | air |  |
| 5 | 4.98 | 2.121 | 1.534 / 55.7 | element 3, asphere |
| 6 | -11.61 | 0.1 | air | asphere |
| 7 | -62.32 | 1.232 | 1.615 / 26.0 | element 4, asphere |
| 8 | 4.14 | 1.442 | air | asphere |
| 9 | 4.85 | 1.109 | 1.671 / 19.2 | element 5, asphere |
| 10 | 23.10 | 0.1 | air | asphere |
| 11 | 14.73 | 0.5 | 1.615 / 26.0 | element 6, asphere |
| 12 | 3.27 | 1.505 | air | asphere |
| 13 | 6.12 | 0.899 | 1.544 / 56.1 | element 7, asphere |
| 14 | 12.25 | 8.403 | air | asphere |
| 15 | infinity | 0.21 | 1.519 / 64.2 | filter or cover glass |
| 16 | infinity | 0.379 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 5 | -0.66498 | 2.9E-04 | 0 | 0 | 0 | 0 |
| 6 | -2.29482 | 7.5E-04 | -2E-05 | 0 | 0 | 0 |
| 7 | 23.17055 | -1.45E-03 | 1.2E-04 | 0 | 0 | 0 |
| 8 | 0.0599 | -3.27E-03 | 2E-05 | -1E-05 | 0 | 0 |
| 9 | 0.06127 | -2.76E-03 | 2E-04 | -1E-05 | 0 | 0 |
| 10 | -2.70287 | -2.98E-03 | 3.1E-04 | -2E-05 | 0 | 0 |
| 11 | 3.07508 | -2.67E-03 | -5E-05 | 4E-05 | -1E-05 | 0 |
| 12 | -0.07208 | -5.83E-03 | 3.6E-04 | 1.1E-04 | 2E-05 | -1E-05 |
| 13 | -1.03685 | -5.51E-03 | 2.5E-04 | 8E-05 | 1E-05 | 0 |
| 14 | -8.4343 | -3.66E-03 | 0 | 3E-05 | 1E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 19 | mm | 0.125 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rays in the inner 75 percent of the aperture meet within 11 micrometers (rms). Rays at the edge of
  the full aperture do not meet: the aspheric terms are printed with few digits or the aperture is
  smaller in use.
