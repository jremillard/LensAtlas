# Camera lens, 8 elements, 16.567 mm, f/2.3

- lens: US12823948B2/table-37
- source: US12823948B2
- example: Table 37, TABLE-US-00037 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16.567
- f_number: 2.3
- half_field_deg: 12.02
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging system". It
has 8 elements and 12 aspheric surfaces. The focal length is 16.567 mm at f/2.3, with a half field
of 12.02 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 7. No expected value depends on it.
- F-number 2.3 (focal length divided by entrance pupil diameter).
- Half field: 12.02 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air |  |
| 2 | 8.418 | 1.3 | 1.536 / 55.7 | element 1, asphere |
| 3 | 12.226 | 1.15 | air | asphere |
| 4 | infinity | 3.2 | 1.931 / 20.9 | element 2 |
| 5 | infinity | 3.2 | 1.931 / 20.9 | element 3 |
| 6 | infinity | 3.3 | air |  |
| 7 | 4.055 | 1.828 | 1.536 / 55.7 | element 4, asphere |
| 8 | -7.720 | 0.109 | air | asphere |
| 9 | -7.722 | 1.135 | 1.619 / 25.9 | element 5, asphere |
| 10 | 3.710 | 1 | air | asphere |
| 11 | -15.694 | 0.4 | 1.546 / 56.3 | element 6, asphere |
| 12 | -18.253 | 0.1 | air | asphere |
| 13 | 79.941 | 1.104 | 1.667 / 20.4 | element 7, asphere |
| 14 | -4.271 | 0.523 | air | asphere |
| 15 | -11.824 | 0.7 | 1.644 / 23.5 | element 8, asphere |
| 16 | 10.518 | 4.3 | air | asphere |
| 17 | infinity | 0.11 | 1.518 / 64.2 | filter or cover glass |
| 18 | infinity | 1.665 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | -7.64 | 2.17E-03 | -9.41E-05 | 8.83E-06 | 1.33E-07 | -1.82E-07 | 2.75E-08 | -2.02E-09 | 7.55E-11 | -1.14E-12 |
| 3 | 4.74 | 5.76E-04 | -1.32E-04 | 4E-05 | -6.81E-06 | 6.48E-07 | -2.3E-08 | -1.11E-09 | 1.24E-10 | -3.05E-12 |
| 7 | 1.02 | -3.27E-04 | -5.98E-04 | 5.98E-05 | 7.18E-05 | -5.7E-05 | 1.82E-05 | -3.14E-06 | 2.87E-07 | -1.11E-08 |
| 8 | 0.617 | 9.41E-03 | -3.14E-03 | 9.09E-04 | -2.59E-04 | 6.37E-05 | -1.13E-05 | 1.33E-06 | -9.2E-08 | 2.75E-09 |
| 9 | 2.41 | -2.07E-04 | 1.76E-04 | 2.78E-05 | 1.27E-06 | 0 | 0 | 0 | 0 | 0 |
| 10 | -1.66 | -8.82E-03 | 2.84E-04 | 5.07E-03 | -5.07E-03 | 2.79E-03 | -9.33E-04 | 1.88E-04 | -2.09E-05 | 9.88E-07 |
| 11 | 46.6 | -3.5E-03 | 2.84E-05 | 2.02E-04 | -5E-05 | -3.61E-06 | 0 | 0 | 0 | 0 |
| 12 | 34.6 | 3.33E-03 | 4.53E-05 | -1.34E-04 | -1.53E-05 | 0 | 0 | 0 | 0 | 0 |
| 13 | 44.4 | 3.35E-03 | 1.2E-03 | -6.36E-04 | 3.09E-05 | 1.99E-05 | -3.84E-06 | 2.95E-07 | -1.07E-08 | 1.51E-10 |
| 14 | -1.74 | 6.15E-03 | -1.04E-03 | 3.01E-05 | -4.17E-05 | 4.9E-06 | 1.63E-06 | -3.58E-07 | 2.47E-08 | -5.81E-10 |
| 15 | 0 | -4.76E-03 | -1.22E-03 | 3.4E-06 | 8.52E-06 | -3.18E-07 | 0 | 0 | 0 | 0 |
| 16 | 4.7 | -1.36E-02 | 6.91E-04 | -3.99E-05 | 8.84E-07 | 5.36E-08 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.567 | mm | 0.113 | printed | TABLE-US-00037 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The text only says that the stop is inside the second lens group. Surface 7 is our choice. Rays
  from the whole field come together best with it.
