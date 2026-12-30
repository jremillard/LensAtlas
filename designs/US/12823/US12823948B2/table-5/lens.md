# Telephoto lens, 8 elements, 20 mm, f/3

- lens: US12823948B2/table-5
- source: US12823948B2
- example: Table 5, TABLE-US-00005 in text.md
- type: telephoto lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 20
- f_number: 3
- half_field_deg: 10.9
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging system". It
has 8 elements and 12 aspheric surfaces. The focal length is 20 mm at f/3, with a half field of 10.9
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 8. No expected value depends on it.
- F-number 3 (focal length divided by entrance pupil diameter).
- Half field: 10.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air |  |
| 2 | 9.284 | 1.25 | 1.535 / 55.7 | element 1, asphere |
| 3 | 14.058 | 1.16 | air | asphere |
| 4 | infinity | 3.1 | 1.717 / 29.5 | element 2 |
| 5 | infinity | 3.1 | 1.717 / 29.5 | element 3 |
| 6 | infinity | 2.767 | air |  |
| 7 | 4.347 | 1.663 | 1.535 / 55.7 | element 4, asphere |
| 8 | -9.646 | 0.224 | air | asphere |
| 9 | -8.216 | 1.11 | 1.614 / 25.9 | element 5, asphere |
| 10 | 3.670 | 0.533 | air | asphere |
| 11 | 20.533 | 0.369 | 1.544 / 56.0 | element 6, asphere |
| 12 | 18.483 | 0.338 | air | asphere |
| 13 | 30.090 | 1.48 | 1.660 / 20.4 | element 7, asphere |
| 14 | -4.249 | 0.36 | air | asphere |
| 15 | -6.105 | 0.505 | 1.639 / 23.5 | element 8, asphere |
| 16 | 48.055 | 5.392 | air | asphere |
| 17 | infinity | 0.21 | 1.518 / 64.2 | filter or cover glass |
| 18 | infinity | 3.58 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | -3.68 | 1.4E-03 | -4.91E-05 | 1.18E-05 | -9.19E-07 | -5.67E-08 | 1.89E-08 | -1.65E-09 | 6.53E-11 | -1E-12 |
| 3 | 9.16 | 7.65E-04 | -1.57E-04 | 5.72E-05 | -1.25E-05 | 1.72E-06 | -1.49E-07 | 7.87E-09 | -2.33E-10 | 2.96E-12 |
| 7 | 0.989 | -1.12E-04 | -1.65E-04 | -2E-04 | 1.88E-04 | -8.94E-05 | 2.33E-05 | -3.43E-06 | 2.66E-07 | -8.35E-09 |
| 8 | 0.0371 | 7.93E-03 | -2.89E-03 | 1.09E-03 | -4.44E-04 | 1.31E-04 | -2.37E-05 | 2.36E-06 | -1.03E-07 | 6.65E-10 |
| 9 | 1.02 | -9.03E-05 | 3.86E-05 | 5.01E-06 | 3.62E-07 | 0 | 0 | 0 | 0 | 0 |
| 10 | -1.03 | -9.66E-03 | 4.21E-03 | -1.35E-03 | 6.06E-04 | -2.4E-04 | 6.67E-05 | -9.82E-06 | 5.97E-07 | -6.5E-09 |
| 11 | 83.1 | -3.35E-04 | -5.11E-05 | 3.59E-05 | 2.72E-05 | 5.61E-06 | 0 | 0 | 0 | 0 |
| 12 | 80 | 1.61E-03 | 6.71E-04 | 5.78E-05 | -2.24E-05 | 0 | 0 | 0 | 0 | 0 |
| 13 | 5.07 | -9.25E-04 | 2.12E-03 | -1.61E-04 | -5.88E-05 | 1.24E-05 | -1.03E-06 | 4.37E-08 | -9.48E-10 | 8.33E-12 |
| 14 | -1.43 | 3.47E-03 | 4.98E-05 | -3.08E-04 | 5.25E-05 | -1.15E-05 | 2.87E-06 | -3.51E-07 | 1.93E-08 | -3.91E-10 |
| 15 | 0 | -3.57E-03 | -1.2E-03 | -2.46E-04 | 3.31E-05 | 3.64E-06 | 0 | 0 | 0 | 0 |
| 16 | 52.8 | -8.74E-03 | -2.54E-04 | 5.39E-05 | 2.92E-06 | 6.38E-08 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 20 | mm | 0.08 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rays in the inner 85 percent of the aperture meet within 25 micrometers (rms). Rays at the edge of
  the full aperture do not meet: the aspheric terms are printed with few digits or the aperture is
  smaller in use.
- The text only says that the stop is inside the second lens group. Surface 8 is our choice. Rays
  from the whole field come together best with it.
