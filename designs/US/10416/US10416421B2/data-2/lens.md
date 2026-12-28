# Zoom lens, 18 elements, 18.51 to 130.98 mm, f/3.59 to 5.88

- lens: US10416421B2/data-2
- source: US10416421B2
- example: Numerical Data 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.51 to 130.98
- f_number: 3.59 to 5.88
- half_field_deg: 36.43 to 5.95
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 18 elements and 5 aspheric surfaces. The focal length is 18.51 to 130.98
mm at f/3.59 to 5.88, with a half field of 36.43 to 5.95 degrees. The table gives 3 positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d24 | d26 | d33 |
|---|---|---|---|---|---|---|---|---|
| 1 | 18.51 | 3.59 | 36.43 | 0.9 | 19.43 | 6.96 | 2.12 | 10.99 |
| 2 | 49.01 | 4.82 | 15.57 | 18.66 | 6.56 | 4.24 | 4.84 | 24.52 |
| 3 | 130.98 | 5.88 | 5.95 | 37.59 | 1 | 7.88 | 1.2 | 36.57 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 98.939 | 1.5 | 1.95375 / 32.3 | element 1 |
| 2 | 46.353 | 6.35 | 1.497 / 81.5 | element 2 |
| 3 | -551.56 | 0.15 | air |  |
| 4 | 43.233 | 5.25 | 1.6779 / 55.3 | element 3 |
| 5 | 262.773 | d5 | air |  |
| 6 | 121.432 | 1.4 | 1.8322 / 40.1 | element 4, asphere |
| 7 | 12.254 | 5.23 | air |  |
| 8 | -22.152 | 1 | 1.804 / 46.6 | element 5 |
| 9 | 44.415 | 0.15 | air |  |
| 10 | 28.967 | 4.49 | 1.85478 / 24.8 | element 6 |
| 11 | -26.212 | 1.67 | air |  |
| 12 | -14.622 | 0.9 | 1.8515 / 40.8 | element 7 |
| 13 | -24.092 | d13 | air |  |
| 14 | infinity | 1 | air | stop |
| 15 | 16.202 | 3.63 | 1.58313 / 59.4 | element 8, asphere |
| 16 | -54.661 | 4.17 | air | asphere |
| 17 | 75.897 | 0.8 | 1.713 / 53.9 | element 9 |
| 18 | 19.749 | 1.37 | air |  |
| 19 | 26.914 | 3.26 | 1.58313 / 59.4 | element 10, asphere |
| 20 | -16.128 | 0.8 | 1.72047 / 34.7 | element 11 |
| 21 | -36.429 | 1.2 | air |  |
| 22 | -80.39 | 0.8 | 1.91082 / 35.3 | element 12 |
| 23 | 16.013 | 3.46 | 1.51823 / 58.9 | element 13 |
| 24 | -17.976 | d24 | air |  |
| 25 | 16.502 | 2.74 | 1.497 / 81.5 | element 14 |
| 26 | 47.769 | d26 | air |  |
| 27 | 40.684 | 1 | 1.76802 / 49.2 | element 15 |
| 28 | 14.03 | 3.41 | air | asphere |
| 29 | -29.288 | 3.38 | 1.64769 / 33.8 | element 16 |
| 30 | -12.345 | 0.8 | 1.7725 / 49.6 | element 17 |
| 31 | -71.547 | 0.22 | air |  |
| 32 | 30.475 | 3.8 | 1.5927 / 35.3 | element 18 |
| 33 | -27143.757 | d33 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 1.56125E-05 | -1.46077E-08 | -1.5975E-11 | 1.28902E-12 |
| 15 | -1.6765 | 2.51019E-05 | -6.26491E-09 | 2.85233E-09 | -4.01479E-12 |
| 16 | 0 | 2.33556E-05 | 4.78258E-08 | 2.75332E-09 | -9.18626E-12 |
| 19 | 0 | -1.851E-05 | 6.63887E-08 | 4.47635E-10 | -2.00277E-11 |
| 28 | 0 | -5.66498E-06 | -6.0917E-08 | -6.80892E-10 | 1.28188E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.51 | mm | 0.074 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 10.99 | mm | 0.044 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 36.43 deg, position 1 | 13.66 | mm | 0.273 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 49.01 | mm | 0.196 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 24.52 | mm | 0.0981 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 15.57 deg, position 2 | 13.66 | mm | 0.273 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 130.98 | mm | 0.524 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 36.57 | mm | 0.146 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 5.95 deg, position 3 | 13.66 | mm | 0.273 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, radii, distance to the image.
- **Doubtful values** `ih_1` (calculated 12.9501), `ih_2` (calculated 14.0139): the printed height
  is that without distortion.
