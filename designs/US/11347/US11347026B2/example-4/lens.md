# Projection zoom lens with an image inside, 19 elements, 8.79 to 8.66 mm, f/2.3

- lens: US11347026B2/example-4
- source: US11347026B2
- example: Example 4, in text.md
- type: projection lens
- elements: 19
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 8.79 to 8.66
- f_number: 2.3
- half_field_deg: 58.34 to 58.72
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens with an image inside by Canon from the patent "Imaging optical system and
image projection apparatus". It has 19 elements with 6 aspheric surfaces. The focal length is 8.79
to 8.66 mm at f/2.3, with a half field of 58.34 to 58.72 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 24.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d13 | d21 | d23 | d33 | object distance |
|---|---|---|---|---|---|---|---|---|
| 1 | 8.79 | 2.3 | 58.34 | 2.725 | 7.267 | 23.895 | 4.517 | 844 |
| 2 | 8.95 | 2.3 | 57.85 | 3.597 | 5.562 | 24.182 | 5.062 | 420 |
| 3 | 8.66 | 2.3 | 58.72 | 2 | 8.673 | 23.731 | 4 | 3600 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 65.7675 | 4 | 1.6968 / 55.53 |  |
| 2 | 35.4636 | 6 | air |  |
| 3 | 49.7112 | 3.5 | 1.80625 / 40.91 | asphere |
| 4 | 18 | 27.9319 | air | asphere |
| 5 | -25 | 2 | 1.84666 / 23.78 |  |
| 6 | 42.8178 | 8.8278 | 1.618 / 63.39 |  |
| 7 | -21.015 | 2 | air |  |
| 8 | 79.4301 | 4.7766 | 1.618 / 63.39 |  |
| 9 | -23 | 1.8 | 1.84666 / 23.78 |  |
| 10 | 58.6068 | 5.5148 | 1.618 / 63.39 |  |
| 11 | -30.297 | 27.3884 | air |  |
| 12 | 84.7195 | 5.8394 | 1.80809 / 22.76 |  |
| 13 | infinity | d13 | air |  |
| 14 | 35.0182 | 10.6265 | 1.84666 / 23.78 | asphere |
| 15 | 240.873 | 40.0648 | air |  |
| 16 | -50 | 2.5 | 1.58313 / 59.38 | asphere |
| 17 | 19.7594 | 16.3862 | air | asphere |
| 18 | -43.0184 | 5.4123 | 1.8061 / 40.93 |  |
| 19 | -31.4626 | 4.7117 | air |  |
| 20 | infinity | 5.1806 | 1.8061 / 40.93 |  |
| 21 | -67.543 | d21 | air |  |
| 22 | 42.6261 | 6.1597 | 1.85478 / 24.80 |  |
| 23 | 188.7726 | d23 | air |  |
| 24 | infinity | 10.0979 | air | stop |
| 25 | -42.1638 | 1.5 | 1.80518 / 25.46 |  |
| 26 | 23.5173 | 8.3979 | 1.48749 / 70.24 |  |
| 27 | -24.264 | 3.5477 | air |  |
| 28 | -18.3332 | 2 | 1.68893 / 31.07 |  |
| 29 | infinity | 1 | air |  |
| 30 | 344.1939 | 9.9962 | 1.43875 / 94.66 |  |
| 31 | -25.7273 | 1.0429 | air |  |
| 32 | 144.7302 | 8.0975 | 1.53775 / 74.70 |  |
| 33 | -40.3564 | d33 | air |  |
| 34 | 65.9354 | 5.2961 | 1.61881 / 63.85 | asphere |
| 35 | -6705.4987 | 4 | air |  |
| 36 | infinity | 38.5 | 1.51633 / 64.14 | plane plate |
| 37 | infinity | 19.5 | 1.80518 / 25.43 | plane plate |
| 38 | infinity | 8.5065 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | 0 | 5.14563E-06 | -4.31485E-10 | 3.21002E-12 | -4.1879E-15 | 8.09777E-19 | 0 |
| 4 | -0.628478 | -1.70995E-05 | 2.11187E-08 | 1.82247E-11 | -1.86998E-13 | 1.53461E-16 | 0 |
| 14 | 0 | -3.26127E-06 | -1.22846E-09 | 1.99537E-12 | -7.84711E-15 | 9.12634E-18 | -4.61432E-21 |
| 16 | 0 | -2.15738E-05 | 5.35155E-08 | -5.60339E-11 | 4.62602E-14 | 0 | 0 |
| 17 | 0 | -7.74211E-05 | 1.59385E-07 | -4.18206E-10 | 4.41204E-13 | -9.52763E-28 | -1.65042E-18 |
| 34 | 0 | -6.87581E-07 | -6.99828E-10 | 1.95465E-12 | -9.53152E-15 | 1.6215E-17 | -1.24616E-20 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.79 | mm | 0.0352 | printed | Table 4 |
| f_2 | focal length | position 2 | 8.95 | mm | 0.0358 | printed | Table 4 |
| f_3 | focal length | position 3 | 8.66 | mm | 0.0346 | printed | Table 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light makes a real image inside the lens, between the front and the rear part. A usual sign
  rule makes the focal length negative. The patent prints its absolute value.
- The three positions are the printed projection distances: reference, near and far.
- The patent prints aspheric terms of about 1E-30 and smaller. They have no effect and are left out.
- The table was read by an AI from the text of the patent and traced before it was taken.
