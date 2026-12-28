# Zoom lens, 17 elements, 12.36 to 98 mm, f/4.08

- lens: US10061106B2/example-8
- source: US10061106B2
- example: Example 8, TABLE-US-00008 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.36 to 98
- f_number: 4.08
- half_field_deg: 41.55 to 6.07
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus using the
same". It has 17 elements and 6 aspheric surfaces. The focal length is 12.36 to 98 mm at f/4.08,
with a half field of 41.55 to 6.07 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d12 | d23 | d26 |
|---|---|---|---|---|---|---|---|
| 1 | 12.36 | 4.08 | 41.555 | 0.63 | 36.14 | 2.51 | 5.52 |
| 2 | 34.63 | 4.09 | 16.895 | 22.06 | 11.89 | 11.14 | 12.24 |
| 3 | 98 | 4.08 | 6.07 | 53.63 | 1.3 | 19.27 | 12.61 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 94.644 | 2.5 | 1.85478 / 24.8 | element 1 |
| 2 | 68.036 | 7.05 | 1.497 / 81.54 | element 2 |
| 3 | infinity | 0.15 | air |  |
| 4 | 60.062 | 5.1 | 1.497 / 81.54 | element 3 |
| 5 | 173.633 | d5 | air |  |
| 6 | 202.797 | 1.65 | 1.88202 / 37.22 | element 4, asphere |
| 7 | 14.079 | 7.4 | air | asphere |
| 8 | -20.58 | 1 | 1.59282 / 68.62 | element 5 |
| 9 | 34.497 | 4.23 | 2.00069 / 25.46 | element 6 |
| 10 | -39.61 | 1.41 | air |  |
| 11 | -19.623 | 1.2 | 1.83481 / 42.73 | element 7 |
| 12 | -37.436 | d12 | air |  |
| 13 | infinity | 1.5 | air | stop |
| 14 | 23.558 | 4.21 | 1.58313 / 59.38 | element 8, asphere |
| 15 | -297.671 | 4.1 | air | asphere |
| 16 | 55.026 | 3.62 | 1.497 / 81.54 | element 9 |
| 17 | -45.245 | 0.5 | air |  |
| 18 | 64.615 | 1 | 1.91082 / 35.25 | element 10 |
| 19 | 15.638 | 3.58 | 1.497 / 81.54 | element 11 |
| 20 | 45 | 1.2 | air |  |
| 21 | 23.579 | 0.8 | 1.85478 / 24.8 | element 12 |
| 22 | 17.001 | 5.3 | 1.58313 / 59.38 | element 13 |
| 23 | -55.002 | d23 | air | asphere |
| 24 | 135.353 | 0.9 | 1.83481 / 42.73 | element 14 |
| 25 | 11 | 3.15 | 1.80809 / 22.76 | element 15 |
| 26 | 17.566 | d26 | air |  |
| 27 | 30 | 1.2 | 2.001 / 29.13 | element 16 |
| 28 | 20.204 | 9.95 | 1.51633 / 64.14 | element 17 |
| 29 | -31.36 | 11.12 | air | asphere |
| 30 | infinity | 4 | 1.51633 / 64.14 |  |
| 31 | infinity | 0.8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 6 | 0 | -7.61514E-06 | 1.72618E-07 | -7.7314E-10 | 1.40082E-12 | 0 | 0 |
| 7 | 0 | -3.27699E-05 | 1.47073E-07 | -2.57495E-09 | 6.0598E-11 | -5.97956E-13 | 1.88456E-15 |
| 14 | 0 | -7.00824E-06 | -1.8054E-08 | -1.23124E-10 | 4.63732E-13 | 0 | 0 |
| 15 | 0 | 1.8838E-05 | -3.00983E-08 | -3.56964E-11 | 0 | 0 | 0 |
| 23 | 0 | 9.95603E-06 | -8.71075E-09 | 2.57174E-10 | -1.23011E-12 | 0 | 0 |
| 29 | 0 | 1.0089E-06 | -6.12315E-08 | 1.92293E-10 | -6.86329E-13 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.36 | mm | 0.0494 | printed | TABLE-US-00008 or the text next to it |
| f_2 | focal length | position 2 | 34.63 | mm | 0.139 | printed | TABLE-US-00008 or the text next to it |
| f_3 | focal length | position 3 | 98 | mm | 0.392 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
