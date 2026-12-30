# Camera lens, 6 elements, 11.89 mm, f/1.85

- lens: US9594232B2/table-3
- source: US9594232B2
- example: Table 3, TABLE-US-00003 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 11.89
- f_number: 1.85
- half_field_deg: 32.9
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by ABILITY ENTERPRISE CO., LTD. from the patent "Optical lens". It has 6 elements and
12 aspheric surfaces. The focal length is 11.89 mm at f/1.85, with a half field of 32.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number 1.85 (focal length divided by entrance pupil diameter).
- Half field: 32.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.927 | 1.411 | 1.85 / 40 | element 1, asphere |
| 2 | -249.9 | 0.3 | air | asphere |
| 3 | 17.968 | 0.55 | 1.64 / 24 | element 2, asphere |
| 4 | 5.297 | 0.611 | air | asphere |
| 5 | 14.966 | 2.77 | 1.535 / 57 | element 3, asphere |
| 6 | -7.645 | 0.1 | air | asphere |
| 7 | 7.92 | 1.37 | 1.64 / 24 | element 4, asphere |
| 8 | 5.19 | 2.29 | air | asphere |
| 9 | -13.044 | 1.49 | 1.535 / 57 | element 5, asphere |
| 10 | -3.398 | 0.15 | air | asphere |
| 11 | -50.21 | 1.78 | 1.535 / 57 | element 6, asphere |
| 12 | 3.84 | 1.01 | air | asphere |
| 13 | infinity | 0.3 | 1.5233 / 54.517 | filter or cover glass |
| 14 | infinity | 0.4 | air |  |
| 15 | infinity | 0.5 | 1.5167 / 64.167 | filter or cover glass |
| 16 | infinity | 1.2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -14.77751 | 6.16513E-04 | -1.022E-04 | 1.06E-07 | 5.37E-08 | -7.16E-09 | 4.77E-10 | 0 |
| 2 | 0 | 1.057971E-03 | -2.778E-04 | 1.77E-05 | -8.7E-07 | 2.22E-08 | 3E-10 | 0 |
| 3 | 9.981192 | -1.221668E-03 | -1.16E-04 | 1.49E-05 | -9.76E-07 | 2.86E-08 | 7.47E-11 | 0 |
| 4 | -4.36996 | -9.05178E-04 | 5.043E-05 | 3.67E-07 | -2.16E-07 | 6.32E-09 | 5.66E-11 | 0 |
| 5 | -5.040972 | 2.60241E-04 | -7.08E-05 | 7.68E-06 | -3.47E-07 | 1.03E-08 | -1.59E-10 | 0 |
| 6 | -13.42125 | -1.954462E-03 | 1.266E-04 | -7.81E-06 | 2.2E-07 | -2.07E-09 | 1.64E-11 | 0 |
| 7 | -1.730793 | -9.92721E-04 | 6.701E-05 | -2.35E-06 | 3.47E-08 | -9.51E-10 | 3.41E-11 | -2.3E-12 |
| 8 | -6.222496 | 1.496533E-03 | -1.122E-04 | 8.65E-06 | -3.83E-07 | 7.01E-09 | 8.39E-11 | -4.7E-12 |
| 9 | -2.085693 | 2.514296E-03 | -2.77E-04 | 2.98E-05 | -1.67E-06 | 4.52E-08 | -6.51E-10 | 3.85E-15 |
| 10 | -5.536593 | -4.87966E-04 | -5.094E-05 | 2.02E-05 | -1.01E-06 | 1.85E-08 | -1.89E-10 | 8.25E-13 |
| 11 | 0 | -2.302029E-03 | -2.74E-04 | 5.09E-05 | -3.63E-06 | 1.26E-07 | -1.72E-09 | -9.4E-13 |
| 12 | -8.788302 | -2.82851E-03 | 1.279E-04 | -4.4E-06 | 8.29E-08 | -7.83E-10 | 2.41E-12 | -1E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 11.89 | mm | 0.159 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 32.9 deg | 8 | mm | 0.16 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Table 7 prints EFL 10.62 for this lens and 11.89 for the third one. The lens tables give 12.0 and
  10.6, and image height and half field agree with that: the two numbers have changed places in
  Table 7.
