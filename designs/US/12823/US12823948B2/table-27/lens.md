# Camera lens, 8 elements, 16.57 mm, f/2.4

- lens: US12823948B2/table-27
- source: US12823948B2
- example: Table 27, TABLE-US-00027 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16.57
- f_number: 2.4
- half_field_deg: 12.02
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging system". It
has 8 elements and 12 aspheric surfaces. The focal length is 16.57 mm at f/2.4, with a half field of
12.02 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 7. No expected value depends on it.
- F-number 2.4 (focal length divided by entrance pupil diameter).
- Half field: 12.02 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air |  |
| 2 | 8.496 | 1.3 | 1.5356 / 55.7 | element 1, asphere |
| 3 | 12.406 | 1.15 | air | asphere |
| 4 | infinity | 3.2 | 1.931 / 20.9 | element 2 |
| 5 | infinity | 3.2 | 1.931 / 20.9 | element 3 |
| 6 | infinity | 3.3 | air |  |
| 7 | 4.053 | 1.851 | 1.536 / 55.7 | element 4, asphere |
| 8 | -7.029 | 0.102 | air | asphere |
| 9 | -7.074 | 1.094 | 1.619 / 25.9 | element 5, asphere |
| 10 | 3.703 | 0.898 | air | asphere |
| 11 | -15.212 | 0.4 | 1.546 / 56.3 | element 6, asphere |
| 12 | -17.684 | 0.1 | air | asphere |
| 13 | 324.547 | 1.199 | 1.667 / 20.4 | element 7, asphere |
| 14 | -4.011 | 0.562 | air | asphere |
| 15 | -10.923 | 0.694 | 1.644 / 23.5 | element 8, asphere |
| 16 | 10.490 | 4.3 | air | asphere |
| 17 | infinity | 0.11 | 1.518 / 64.2 | filter or cover glass |
| 18 | infinity | 1.711 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | -7.86 | 2.06E-03 | -6.5E-05 | 3.88E-06 | 1.3E-06 | -4.13E-07 | 5.62E-08 | -4.05E-09 | 1.52E-10 | -2.31E-12 |
| 3 | 4.94 | 3.54E-04 | -3.77E-05 | 1.76E-05 | -2.53E-06 | -4.14E-09 | 5.09E-08 | -6.67E-09 | 3.63E-10 | -7.45E-12 |
| 7 | 1.05 | -5.96E-04 | -4.46E-04 | 3.8E-06 | 7.66E-05 | -5.21E-05 | 1.63E-05 | -2.87E-06 | 2.7E-07 | -1.08E-08 |
| 8 | 0.625 | 9.83E-03 | -4.1E-03 | 1.61E-03 | -5.68E-04 | 1.57E-04 | -3.11E-05 | 4.08E-06 | -3.15E-07 | 1.06E-08 |
| 9 | 2.42 | -2.03E-04 | 1.67E-04 | 2.64E-05 | 1.46E-06 | 0 | 0 | 0 | 0 | 0 |
| 10 | -1.66 | -9.4E-03 | 2.62E-03 | 2.18E-03 | -2.94E-03 | 1.78E-03 | -6.25E-04 | 1.3E-04 | -1.5E-05 | 7.34E-07 |
| 11 | 47 | -3.7E-03 | -1.84E-05 | 1.93E-04 | -5.14E-05 | -3.64E-06 | 0 | 0 | 0 | 0 |
| 12 | 37.2 | 3.25E-03 | 4.47E-05 | -1.37E-04 | -1.69E-05 | 0 | 0 | 0 | 0 | 0 |
| 13 | -99 | 3.33E-03 | 1.38E-03 | -7.34E-04 | 4.89E-05 | 1.99E-05 | -4.18E-06 | 3.35E-07 | -1.26E-08 | 1.82E-10 |
| 14 | -1.71 | 5.61E-03 | -9.29E-04 | 4.15E-06 | -4.51E-05 | 9.05E-06 | 6.62E-07 | -2.54E-07 | 1.93E-08 | -4.71E-10 |
| 15 | 0 | -4.64E-03 | -1.22E-03 | 3.52E-06 | 8.8E-06 | -1.91E-07 | 0 | 0 | 0 | 0 |
| 16 | 4.66 | -1.36E-02 | 6.91E-04 | -3.94E-05 | 9.38E-07 | 6E-08 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.57 | mm | 0.0859 | printed | TABLE-US-00027 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rays in the inner 75 percent of the aperture meet within 9.8 micrometers (rms). Rays at the edge
  of the full aperture do not meet: the aspheric terms are printed with few digits or the aperture
  is smaller in use.
- The text only says that the stop is inside the second lens group. Surface 7 is our choice. Rays
  from the whole field come together best with it.
