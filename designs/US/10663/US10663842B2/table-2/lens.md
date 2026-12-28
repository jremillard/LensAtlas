# Zoom lens, 18 elements, 22.75 to 39.95 mm, f/2.1 to 2.4

- lens: US10663842B2/table-2
- source: US10663842B2
- example: Table 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 22.75 to 39.95
- f_number: 2.1 to 2.4
- half_field_deg: 30.7 to 18.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Optical system and image projection
apparatus". It has 18 elements and 2 aspheric surfaces. The focal length is 22.75 to 39.95 mm at
f/2.1 to 2.4, with a half field of 30.7 to 18.7 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 18.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d10 | d12 | d15 | d17 | d22 | d28 | d32 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 22.75 | 2.1 | 30.7 | 30.41 | 3.64 | 3.62 | 41.54 | 5.55 | 6.87 | 7.92 |
| 2 | 39.95 | 2.4 | 18.7 | 6.69 | 19.9 | 15.27 | 5.89 | 2 | 19.05 | 30.74 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 823.76 | 3 | 1.516 / 64.1 | element 1, asphere |
| 2 | 64.3 | 10.44 | air |  |
| 3 | 55.96 | 3 | 1.773 / 49.6 | element 2, asphere |
| 4 | 34.3 | 14.14 | air |  |
| 5 | -231.38 | 2.1 | 1.497 / 81.5 | element 3 |
| 6 | 76.89 | 8.98 | air |  |
| 7 | -41.34 | 2 | 1.497 / 81.5 | element 4 |
| 8 | -1088.75 | 2 | air |  |
| 9 | 453.13 | 6.49 | 1.694 / 50.8 | element 5 |
| 10 | -61.85 | d10 | air |  |
| 11 | 84.82 | 5.13 | 1.678 / 55.3 | element 6 |
| 12 | -180.02 | d12 | air |  |
| 13 | 68.91 | 5.64 | 1.717 / 29.5 | element 7 |
| 14 | -106.51 | 1.82 | 1.805 / 25.5 | element 8 |
| 15 | 382.04 | d15 | air |  |
| 16 | -437.78 | 1.6 | 1.717 / 47.9 | element 9 |
| 17 | 52.09 | d17 | air |  |
| 18 | infinity | 7.22 | air | stop |
| 19 | -35 | 1.6 | 1.606 / 43.7 | element 10 |
| 20 | -207.39 | 0.75 | air |  |
| 21 | 103.61 | 5.57 | 1.808 / 22.8 | element 11 |
| 22 | -64.92 | d22 | air |  |
| 23 | -209.02 | 1.8 | 1.855 / 24.8 | element 12 |
| 24 | 59 | 7.54 | 1.516 / 64.1 | element 13 |
| 25 | -59 | 1 | air |  |
| 26 | -508.97 | 8.56 | 1.607 / 56.8 | element 14 |
| 27 | -28.99 | 2 | 1.855 / 24.8 | element 15 |
| 28 | -85.44 | d28 | air |  |
| 29 | 154.13 | 9.15 | 1.439 / 94.7 | element 16 |
| 30 | -43.07 | 2 | air |  |
| 31 | -42.27 | 2.1 | 1.673 / 38.2 | element 17 |
| 32 | -79.35 | d32 | air |  |
| 33 | 80.48 | 4.81 | 1.946 / 18 | element 18 |
| 34 | 239.65 | 4.5 | air |  |
| 35 | infinity | 38.7 | 1.516 / 64 |  |
| 36 | infinity | 19.5 | 1.841 / 25 |  |
| 37 | infinity | 9.76 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 5.46215E-06 | -4.32383E-09 | 5.42399E-12 | -6.22502E-15 | 5.42675E-18 | -2.81161E-21 | 6.35823E-25 |
| 3 | 0 | -3.84084E-06 | 1.14932E-09 | -4.29521E-13 | -6.27667E-17 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 22.75 | mm | 0.091 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 72.5 | mm | 0.29 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 39.95 | mm | 0.16 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 72.5 | mm | 0.29 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  back focus, stop.
- **Doubtful value** `bf_1` (calculated 9.88203): the patent means something else, or the number is
  misprinted.
- **Doubtful value** `bf_2` (calculated 9.40746): printed BF 72.5 is the table distance after r34
  (4.5+38.7+19.5+d37), the same at both zooms, not a paraxial focus.
