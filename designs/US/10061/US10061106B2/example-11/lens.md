# Zoom lens, 17 elements, 12.28 to 98 mm, f/4.08

- lens: US10061106B2/example-11
- source: US10061106B2
- example: Example 11, TABLE-US-00011 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.28 to 98
- f_number: 4.08
- half_field_deg: 41.74 to 6.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus using the
same". It has 17 elements and 6 aspheric surfaces. The focal length is 12.28 to 98 mm at f/4.08,
with a half field of 41.74 to 6.05 degrees. The table gives 3 positions.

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
| 1 | 12.28 | 4.08 | 41.74 | 0.6 | 38.49 | 2.56 | 5.55 |
| 2 | 34.63 | 4.07 | 16.875 | 20.72 | 11.99 | 11.74 | 12.75 |
| 3 | 98 | 4.08 | 6.05 | 54.78 | 1.3 | 19.78 | 12.88 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 97.776 | 2.5 | 1.85478 / 24.8 | element 1 |
| 2 | 70.393 | 7 | 1.497 / 81.54 | element 2 |
| 3 | infinity | 0.15 | air |  |
| 4 | 62.473 | 5.07 | 1.497 / 81.54 | element 3 |
| 5 | 182.546 | d5 | air |  |
| 6 | 233.595 | 2.5 | 1.8061 / 40.92 | element 4, asphere |
| 7 | 13.697 | 8.1 | air | asphere |
| 8 | -21.099 | 1.2 | 1.59282 / 68.62 | element 5 |
| 9 | 35.528 | 3.92 | 2.00069 / 25.46 | element 6 |
| 10 | -51.395 | 1.69 | air |  |
| 11 | -20.079 | 1.3 | 1.83481 / 42.73 | element 7 |
| 12 | -31.621 | d12 | air |  |
| 13 | infinity | 1.5 | air | stop |
| 14 | 24.177 | 4.32 | 1.58313 / 59.38 | element 8, asphere |
| 15 | -202.531 | 3.92 | air | asphere |
| 16 | 43.364 | 3.76 | 1.497 / 81.54 | element 9 |
| 17 | -53.186 | 0.5 | air |  |
| 18 | 85.412 | 1 | 1.91082 / 35.25 | element 10 |
| 19 | 15.74 | 3.55 | 1.497 / 81.54 | element 11 |
| 20 | 45 | 1.2 | air |  |
| 21 | 25.562 | 0.8 | 1.85478 / 24.8 | element 12 |
| 22 | 18.554 | 5.14 | 1.58313 / 59.38 | element 13 |
| 23 | -47.6 | d23 | air | asphere |
| 24 | 171.263 | 0.9 | 1.83481 / 42.73 | element 14 |
| 25 | 11.122 | 3.31 | 1.80809 / 22.76 | element 15 |
| 26 | 19 | d26 | air |  |
| 27 | 30 | 1.3 | 2.001 / 29.13 | element 16 |
| 28 | 19.782 | 9.85 | 1.51633 / 64.14 | element 17 |
| 29 | -32.052 | 11.4 | air | asphere |
| 30 | infinity | 4 | 1.51633 / 64.14 |  |
| 31 | infinity | 0.8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 6 | 0 | -6.23383E-06 | 1.01504E-07 | -3.40772E-10 | 4.60986E-13 | 0 | 0 |
| 7 | 0 | -3.21777E-05 | 3.09142E-08 | -3.76476E-10 | 1.1918E-11 | -1.04587E-13 | 1.67217E-16 |
| 14 | 0 | -4.57303E-06 | -4.16211E-09 | -9.99965E-11 | 5.55856E-13 | 0 | 0 |
| 15 | 0 | 1.92873E-05 | -1.72071E-08 | 1.8839E-11 | 0 | 0 | 0 |
| 23 | 0 | 9.52491E-06 | 8.39073E-10 | 6.01858E-11 | 0 | 0 | 0 |
| 29 | 0 | 2.86058E-06 | -7.29324E-08 | 2.99285E-10 | -1.03066E-12 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.28 | mm | 0.0491 | printed | TABLE-US-00011 or the text next to it |
| f_2 | focal length | position 2 | 34.63 | mm | 0.139 | printed | TABLE-US-00011 or the text next to it |
| f_3 | focal length | position 3 | 98 | mm | 0.392 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
