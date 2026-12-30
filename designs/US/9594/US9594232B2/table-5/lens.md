# Camera lens, 6 elements, 10.62 mm, f/1.88

- lens: US9594232B2/table-5
- source: US9594232B2
- example: Table 5, TABLE-US-00005 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10.62
- f_number: 1.88
- half_field_deg: 37.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by ABILITY ENTERPRISE CO., LTD. from the patent "Optical lens". It has 6 elements and
12 aspheric surfaces. The focal length is 10.62 mm at f/1.88, with a half field of 37.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number 1.88 (focal length divided by entrance pupil diameter).
- Half field: 37.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.61 | 0.92 | 1.62 / 64 | element 1, asphere |
| 2 | 30.25 | 0.1 | air | asphere |
| 3 | 4.48 | 0.4 | 1.61 / 26.65 | element 2, asphere |
| 4 | 3.21 | 0.76 | air | asphere |
| 5 | 20.00 | 2.28 | 1.535 / 57 | element 3, asphere |
| 6 | -5.18 | 0.1 | air | asphere |
| 7 | 5.98 | 0.85 | 1.64 / 24 | element 4, asphere |
| 8 | 3.63 | 2.14 | air | asphere |
| 9 | -10.30 | 1.92 | 1.535 / 57 | element 5, asphere |
| 10 | -2.65 | 0.15 | air | asphere |
| 11 | -168.01 | 1.59 | 1.535 / 57 | element 6, asphere |
| 12 | 2.92 | 1.14 | air | asphere |
| 13 | infinity | 0.3 | 1.5233 / 54.517 | filter or cover glass |
| 14 | infinity | 0.4 | air |  |
| 15 | infinity | 0.5 | 1.5167 / 64.167 | filter or cover glass |
| 16 | infinity | 1.2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -6.32 | 1.132E-03 | -2.07E-04 | -4.32E-06 | 5.37E-08 | -2.65E-08 | 0 |
| 2 | 0 | 2.3E-03 | -5.8E-04 | 2.38E-05 | -1.51E-06 | 4.77E-08 | 0 |
| 3 | -7.88 | -1.92E-03 | -1.95E-04 | 2.12E-05 | -2.01E-06 | 6.13E-08 | 0 |
| 4 | -4.54 | -1.49E-03 | -1.03E-04 | 1.82E-05 | -1.69E-06 | 4.79E-08 | 0 |
| 5 | 0 | 4.34E-04 | -2.57E-04 | 1.37E-05 | -2.68E-07 | 6.44E-09 | 0 |
| 6 | -10.35 | -3.36E-03 | 9E-05 | 1.23E-06 | -5.17E-07 | 2E-08 | 0 |
| 7 | -0.41 | -5.03E-03 | 2.16E-04 | -4.47E-06 | 9.9E-08 | -6.5E-09 | 0 |
| 8 | -5.66 | 8.22E-04 | -1.58E-04 | 1.31E-05 | -4.9E-07 | 5.1E-09 | 0 |
| 9 | 2.34 | 2.82E-03 | -2.33E-04 | 2.8E-05 | -1.56E-06 | 9.95E-09 | 8.52E-10 |
| 10 | -4.24 | -1.93E-03 | -5.7E-05 | 2.51E-05 | -1.18E-06 | -1.78E-08 | 1.42E-09 |
| 11 | 0 | -3.69E-03 | -2.79E-04 | 6.02E-05 | -4.58E-06 | 1.53E-07 | -1.9E-09 |
| 12 | -7.31 | -3.83E-03 | 2E-04 | -7.71E-06 | 1.61E-07 | -1.73E-09 | 7.16E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.62 | mm | 0.0425 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Table 7 prints EFL 11.89 for this lens and 10.62 for the second one. The lens tables give 10.6 and
  12.0, and image height and half field agree with that: the two numbers have changed places in
  Table 7.
