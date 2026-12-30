# Projection lens, 19 elements, 7.5 mm, f/3.5

- lens: US9958652B2/example-2
- source: US9958652B2
- example: Example 2, in text.md
- type: projection lens
- elements: 19
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 7.5
- f_number: 3.5
- half_field_deg: 63
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Canon from the patent "Imaging optical system, image projection optical system
and image projection apparatus". It has 19 elements with 6 aspheric surfaces. The focal length is
7.5 mm at f/3.5, with a half field of 63 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 840 from surface 1.
- Stop: surface 25.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 63 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 57.577 | 3.5 | 1.812 / 25.42 |  |
| 2 | 28.706 | 6.13 | air |  |
| 3 | 54.184 | 3.2 | 1.585 / 59.38 | asphere |
| 4 | 11.297 | 28.2 | air | asphere |
| 5 | 158.432 | 2.5 | 1.854 / 23.78 |  |
| 6 | 16.159 | 6.5 | 1.597 / 67.73 |  |
| 7 | -13.205 | 0.65 | air |  |
| 8 | -10.885 | 1.2 | 1.854 / 23.78 |  |
| 9 | 51.254 | 7.4 | 1.597 / 67.73 |  |
| 10 | -18.016 | 0.5 | air |  |
| 11 | 161.099 | 9.9 | 1.44 / 94.94 |  |
| 12 | -22.171 | 11.15 | air |  |
| 13 | 56.033 | 6 | 1.854 / 23.78 |  |
| 14 | 4721.526 | 6 | air |  |
| 15 | 26.127 | 6.5 | 1.816 / 22.76 |  |
| 16 | 49.952 | 19.81 | air |  |
| 17 | -28.664 | 1.5 | 1.489 / 70.24 |  |
| 18 | 40.575 | 8.4 | air |  |
| 19 | -45.637 | 3 | 1.585 / 59.37 | asphere |
| 20 | 96.068 | 6.32 | air | asphere |
| 21 | -201.101 | 8 | 1.812 / 25.42 |  |
| 22 | -25.619 | 0.5 | air |  |
| 23 | 29.299 | 6.6 | 1.81 / 40.93 |  |
| 24 | 362.374 | 16.55 | air |  |
| 25 | infinity | 5.11 | air | stop |
| 26 | -34.603 | 2 | 1.761 / 27.51 |  |
| 27 | 26.606 | 4.2 | 1.591 / 61.13 |  |
| 28 | -23.634 | 2 | air |  |
| 29 | -15.003 | 1.5 | 1.839 / 37.16 |  |
| 30 | 26.81 | 8 | 1.597 / 67.73 |  |
| 31 | -24.598 | 0.5 | air |  |
| 32 | 68.959 | 9.5 | 1.597 / 67.73 |  |
| 33 | -28.519 | 1 | air |  |
| 34 | -80.302 | 6.2 | 1.585 / 59.38 | asphere |
| 35 | -28.806 | 2 | air | asphere |
| 36 | infinity | 35 | 1.518 / 64.14 | plane plate |
| 37 | infinity | 2 | air |  |
| 38 | infinity | 17.7 | 1.812 / 25.43 | plane plate |
| 39 | infinity | 0.5 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 3.3256E-05 | -5.79E-08 | 1.2997E-10 | -2.1688E-13 | 1.8817E-16 | -3.0571E-20 | -1.0706E-22 |
| 4 | -1.00837 | -1.0809E-05 | 2.9465E-07 | -1.247E-09 | 4.1291E-12 | -2.4272E-14 | 6.6583E-17 | -6.1009E-20 |
| 19 | 0 | 5.1226E-05 | 6.2372E-08 | -1.3124E-09 | -5.1802E-12 | 9.5519E-14 | -3.9461E-16 | 5.8023E-19 |
| 20 | 0 | 7.4148E-05 | -3.6237E-07 | 1.4207E-09 | -1.302E-11 | 9.0924E-14 | -3.0403E-16 | 3.9255E-19 |
| 34 | 0 | -2.0267E-05 | -3.3623E-08 | 1.2964E-10 | -3.7645E-13 | 1.5451E-15 | 1.9887E-18 | -7.2994E-21 |
| 35 | 0 | -6.4477E-06 | -1.7938E-08 | 1.6605E-12 | 6.2699E-13 | -3.2141E-15 | 1.0281E-17 | -9.9639E-21 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.5 | mm | 0.03 | printed | Table 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
