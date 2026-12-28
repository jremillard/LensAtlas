# Zoom lens, 16 elements, 12.241 to 98.028 mm, f/4.08

- lens: US10656398B2/example-5
- source: US10656398B2
- example: Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.241 to 98.028
- f_number: 4.08
- half_field_deg: 42.8 to 6.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus using the
same". It has 16 elements and 8 aspheric surfaces. The focal length is 12.241 to 98.028 mm at
f/4.08, with a half field of 42.8 to 6.05 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d12 | d21 | d24 | d28 |
|---|---|---|---|---|---|---|---|---|
| 1 | 12.241 | 4.08 | 42.8 | 0.6 | 63.803 | 2.5 | 5.478 | 18.479 |
| 2 | 34.633 | 4.08 | 17.05 | 20.3 | 28.711 | 6.739 | 19.778 | 15.332 |
| 3 | 98.028 | 4.08 | 6.05 | 36.609 | 1 | 21.329 | 16.262 | 15.66 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 79.408 | 2 | 1.85478 / 24.8 | element 1 |
| 2 | 59.668 | 5.539 | 1.497 / 81.61 | element 2 |
| 3 | 235.475 | 0.15 | air |  |
| 4 | 53.577 | 4.446 | 1.497 / 81.61 | element 3 |
| 5 | 233.265 | d5 | air |  |
| 6 | 198.906 | 1.8 | 1.8061 / 40.92 | element 4, asphere |
| 7 | 14.495 | 11.3 | air | asphere |
| 8 | -22.422 | 1.2 | 1.497 / 81.61 | element 5 |
| 9 | 369.232 | 4.042 | 1.85478 / 24.8 | element 6 |
| 10 | -33.522 | 0.47 | air |  |
| 11 | -30.265 | 1.2 | 1.8061 / 40.92 | element 7, asphere |
| 12 | -52.305 | d12 | air | asphere |
| 13 | infinity | 1.5 | air | stop |
| 14 | 24.819 | 6 | 1.58313 / 59.38 | element 8, asphere |
| 15 | -59.945 | 0.966 | air | asphere |
| 16 | 45.695 | 6.394 | 1.54814 / 45.79 | element 9 |
| 17 | -29.322 | 1 | 1.83481 / 42.73 | element 10 |
| 18 | -40.872 | 0.512 | air |  |
| 19 | -430.143 | 1 | 1.90366 / 31.32 | element 11 |
| 20 | 16.022 | 8.019 | 1.497 / 81.61 | element 12 |
| 21 | -29.237 | d21 | air |  |
| 22 | 76.02 | 1 | 1.883 / 40.8 | element 13 |
| 23 | 11.751 | 1.96 | 1.89286 / 20.36 | element 14 |
| 24 | 15.63 | d24 | air |  |
| 25 | -70.763 | 1 | 1.83481 / 42.73 | element 15 |
| 26 | 110.058 | 0.3 | air |  |
| 27 | 33.654 | 7.739 | 1.497 / 81.61 | element 16, asphere |
| 28 | -20.834 | d28 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | -8.6297E-06 | 2.5958E-08 | -2.1256E-11 | 0 |
| 7 | 0 | -2.0264E-05 | -9.4477E-08 | 2.9605E-10 | -2.2803E-12 |
| 11 | 0 | 7.7031E-06 | -6.1316E-08 | 2.1189E-12 | 0 |
| 12 | 0 | 6.7012E-07 | -5.7023E-08 | 0 | 0 |
| 14 | 0 | -8.1238E-06 | 2.4677E-08 | -3.5824E-11 | 5E-14 |
| 15 | 0 | 2.1718E-05 | 1.714E-08 | 0 | 0 |
| 27 | 0 | -2.1241E-05 | 1.3862E-08 | 0 | 0 |
| 28 | 0 | 5.1554E-06 | -2.0026E-08 | 3.4886E-11 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.241 | mm | 0.049 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 18.479 | mm | 0.0739 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 34.633 | mm | 0.139 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 15.332 | mm | 0.0613 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 98.028 | mm | 0.392 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 15.66 | mm | 0.0626 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
