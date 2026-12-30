# Telephoto lens, 8 elements, 21 mm, f/2.93

- lens: US12823948B2/table-3
- source: US12823948B2
- example: Table 3, TABLE-US-00003 in text.md
- type: telephoto lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 21
- f_number: 2.93
- half_field_deg: 10.9
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging system". It
has 8 elements and 12 aspheric surfaces. The focal length is 21 mm at f/2.93, with a half field of
10.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 8. No expected value depends on it.
- F-number 2.93 (focal length divided by entrance pupil diameter).
- Half field: 10.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air |  |
| 2 | 9.365 | 1.286 | 1.535 / 55.7 | element 1, asphere |
| 3 | 15.772 | 1.414 | air | asphere |
| 4 | infinity | 3 | 1.717 / 29.5 | element 2 |
| 5 | infinity | 3 | 1.717 / 29.5 | element 3 |
| 6 | infinity | 2.631 | air |  |
| 7 | 4.477 | 1.793 | 1.535 / 55.7 | element 4, asphere |
| 8 | -18.402 | 0.28 | air | asphere |
| 9 | -13.300 | 0.292 | 1.614 / 25.9 | element 5, asphere |
| 10 | 3.892 | 0.511 | air | asphere |
| 11 | 23.464 | 1.743 | 1.544 / 56.0 | element 6, asphere |
| 12 | 22.018 | 0.361 | air | asphere |
| 13 | 22.487 | 1.468 | 1.660 / 20.4 | element 7, asphere |
| 14 | -6.776 | 0.146 | air | asphere |
| 15 | -95.190 | 1.452 | 1.639 / 23.5 | element 8, asphere |
| 16 | 8.957 | 5.392 | air | asphere |
| 17 | infinity | 0.21 | 1.518 / 64.2 | filter or cover glass |
| 18 | infinity | 3.225 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | -4.75 | 1.25E-03 | 4.31E-06 | -1.2E-06 | 5.12E-07 | -9.41E-08 | 1.04E-08 | -6.68E-10 | 2.32E-11 | -3.36E-13 |
| 3 | 10.7 | 3.56E-04 | 6.5E-06 | 4.46E-07 | -1.93E-07 | 2.68E-08 | -1.98E-09 | 7.34E-11 | -1.31E-12 | 9.01E-15 |
| 7 | 0.878 | -1.51E-03 | -2.61E-04 | 1.01E-04 | -5.48E-05 | 1.86E-05 | -4.16E-06 | 5.67E-07 | -4.32E-08 | 1.39E-09 |
| 8 | -4.58 | 5.21E-03 | -2.11E-03 | 8.08E-04 | -2.29E-04 | 4.47E-05 | -5.77E-06 | 4.34E-07 | -1.44E-08 | 3.81E-11 |
| 9 | 0.412 | -1.47E-04 | 5.49E-05 | 1.07E-05 | 2.02E-06 | 0 | 0 | 0 | 0 | 0 |
| 10 | -1.12 | -6.2E-03 | 2.51E-03 | -1.07E-03 | 4.23E-04 | -1.24E-04 | 2.92E-05 | -4.73E-06 | 4.57E-07 | -2.01E-08 |
| 11 | 52.1 | 4.03E-04 | 4.71E-05 | 1.57E-05 | 1.24E-05 | -6.64E-07 | 0 | 0 | 0 | 0 |
| 12 | 76.1 | 8.2E-04 | 4.18E-04 | 1.91E-05 | -2.63E-05 | 0 | 0 | 0 | 0 | 0 |
| 13 | -11.3 | 4.29E-04 | 1.21E-03 | -1.23E-04 | -2.23E-05 | 5.11E-06 | -4.09E-07 | 1.64E-08 | -3.34E-10 | 2.74E-12 |
| 14 | -0.51 | 2.79E-03 | -2.12E-04 | -2.02E-04 | 2.81E-05 | -3.48E-06 | 1.01E-06 | -1.35E-07 | 7.47E-09 | -1.48E-10 |
| 15 | 0 | -3.35E-03 | -1.15E-03 | -1.98E-04 | 2.95E-05 | -1.09E-06 | 0 | 0 | 0 | 0 |
| 16 | 8.68 | -8E-03 | -3.17E-04 | -2.18E-05 | 1.01E-05 | -1.06E-06 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 21 | mm | 0.084 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rays in the inner 85 percent of the aperture meet within 30 micrometers (rms). Rays at the edge of
  the full aperture do not meet: the aspheric terms are printed with few digits or the aperture is
  smaller in use.
- The text only says that the stop is inside the second lens group. Surface 8 is our choice. Rays
  from the whole field come together best with it.
