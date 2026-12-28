# Zoom lens, 19 elements, 15.51 to 130.98 mm, f/3.68 to 6.5

- lens: US11131829B2/example-7
- source: US11131829B2
- example: Numerical Example 7, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 19
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 15.51 to 130.98
- f_number: 3.68 to 6.5
- half_field_deg: 39.97 to 5.95
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus". It has
19 elements and 4 aspheric surfaces. The focal length is 15.51 to 130.98 mm at f/3.68 to 6.5, with a
half field of 39.97 to 5.95 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d13 | d19 | d22 | d25 | d27 | d34 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 15.51 | 3.68 | 39.97 | 0.8 | 20.44 | 3.87 | 1.2 | 3.86 | 1.2 | 12.76 |
| 2 | 45 | 5.03 | 16.89 | 22.02 | 6.65 | 2.15 | 2.92 | 2.71 | 2.35 | 23.92 |
| 3 | 130.98 | 6.5 | 5.95 | 43.58 | 1.17 | 1.2 | 3.87 | 3.85 | 1.2 | 35.17 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 86.487 | 1.6 | 1.95375 / 32.3 | element 1 |
| 2 | 45.458 | 6.82 | 1.497 / 81.5 | element 2 |
| 3 | 428.156 | 0.15 | air |  |
| 4 | 49.811 | 5.59 | 1.6968 / 55.5 | element 3 |
| 5 | 527.493 | d5 | air |  |
| 6 | 79.128 | 1 | 2.001 / 29.1 | element 4 |
| 7 | 12.802 | 4.66 | air |  |
| 8 | -38.413 | 0.8 | 1.91082 / 35.3 | element 5 |
| 9 | 37.02 | 0.25 | air |  |
| 10 | 25.973 | 4.72 | 1.89286 / 20.4 | element 6 |
| 11 | -26.884 | 0.7 | air |  |
| 12 | -20.188 | 1 | 1.91082 / 35.3 | element 7 |
| 13 | -66.336 | d13 | air |  |
| 14 | infinity | 1.74 | air | stop |
| 15 | 22.321 | 2.11 | 1.68893 / 31.2 | element 8, asphere |
| 16 | 817.402 | 0.15 | air |  |
| 17 | 20.916 | 3.09 | 1.57501 / 41.5 | element 9 |
| 18 | -21.606 | 0.8 | 1.7725 / 49.6 | element 10 |
| 19 | 26.44 | d19 | air |  |
| 20 | 23.697 | 1 | 1.78472 / 25.7 | element 11 |
| 21 | 12.718 | 3.08 | 1.58313 / 59.4 | element 12 |
| 22 | -40 | d22 | air | asphere |
| 23 | -41.886 | 1 | 1.74077 / 27.8 | element 13 |
| 24 | 14.194 | 3.14 | 1.65844 / 50.9 | element 14 |
| 25 | -29.112 | d25 | air |  |
| 26 | 14.82 | 3.12 | 1.4971 / 81.6 | element 15, asphere |
| 27 | -99.89 | d27 | air | asphere |
| 28 | 35.562 | 0.7 | 1.834 / 37.2 | element 16 |
| 29 | 11.856 | 2.47 | air |  |
| 30 | -34.612 | 4.6 | 1.5927 / 35.3 | element 17 |
| 31 | -9.13 | 0.8 | 1.7725 / 49.6 | element 18 |
| 32 | 287.83 | 0.15 | air |  |
| 33 | 39.508 | 2.9 | 1.89286 / 20.4 | element 19 |
| 34 | 3118.991 | d34 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 15 | 0 | -2.99366E-06 | -6.88496E-08 | 2.38004E-09 | -2.25075E-11 |
| 22 | 0 | 1.75913E-05 | -4.44467E-08 | -2.41602E-10 | 8.89749E-12 |
| 26 | 0 | -2.72887E-05 | -4.11248E-08 | -5.93343E-09 | -1.30173E-10 |
| 27 | 0 | 2.13547E-05 | 4.28197E-08 | -1.1093E-08 | -6.22477E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.51 | mm | 0.062 | printed | TABLE-US-00007 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 12.76 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 39.97 deg, position 1 | 13 | mm | 0.26 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 45 | mm | 0.18 | printed | TABLE-US-00007 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 23.92 | mm | 0.0957 | printed | TABLE-US-00007 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 16.89 deg, position 2 | 13.66 | mm | 0.273 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 130.98 | mm | 0.524 | printed | TABLE-US-00007 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 35.17 | mm | 0.141 | printed | TABLE-US-00007 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 5.95 deg, position 3 | 13.66 | mm | 0.273 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 12.0358), `ih_2` (calculated 14.5707), `ih_3` (calculated
  14.3856): the printed height is that without distortion.
