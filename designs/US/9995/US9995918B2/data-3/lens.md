# Zoom lens, 12 elements, 56.8 to 241.19 mm, f/4.16 to 5.88

- lens: US9995918B2/data-3
- source: US9995918B2
- example: Numerical Data 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 56.8 to 241.19
- f_number: 4.16 to 5.88
- half_field_deg: 13.52 to 3.24
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 12 elements and 6 aspheric surfaces. The focal length is 56.8 to 241.19
mm at f/4.16 to 5.88, with a half field of 13.52 to 3.24 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d9 | d15 | d17 | d21 | d23 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 56.8 | 4.16 | 13.52 | 7.03 | 25.04 | 10.67 | 7.66 | 15.54 | 38 |
| 2 | 137 | 5.07 | 5.69 | 47.81 | 12.66 | 5.53 | 6.15 | 17.05 | 55.53 |
| 3 | 241.19 | 5.88 | 3.24 | 62.03 | 1.5 | 2.74 | 6.51 | 16.69 | 69.48 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 42.265 | 8.2 | 1.60311 / 60.6 | element 1 |
| 2 | -487.386 | 0.2 | air |  |
| 3 | 121.567 | 3 | 1.58306 / 30.2 | element 2, asphere |
| 4 | 39.929 | d4 | air | asphere |
| 5 | 228.854 | 1 | 1.92411 / 30.7 | element 3 |
| 6 | 15.662 | 3.35 | 1.94719 / 18.9 | element 4 |
| 7 | 43.921 | 2.01 | air |  |
| 8 | -40.012 | 0.8 | 1.73584 / 53.7 | element 5 |
| 9 | 635.989 | d9 | air |  |
| 10 | 165.474 | 2.63 | 1.58306 / 30.2 | element 6, asphere |
| 11 | -55.96 | 4.12 | air | asphere |
| 12 | 28.337 | 5.6 | 1.497 / 81.5 | element 7 |
| 13 | -33.888 | 2 | 2.00069 / 25.5 | element 8 |
| 14 | 262.367 | 4.23 | air |  |
| 15 | infinity | d15 | air | stop |
| 16 | 42.636 | 4.31 | 1.58313 / 59.4 | element 9, asphere |
| 17 | -38.499 | d17 | air | asphere |
| 18 | -45.076 | 1.34 | 1.834 / 37.2 | element 10 |
| 19 | -33.037 | 2.31 | air |  |
| 20 | -38.593 | 1 | 1.497 / 81.5 | element 11 |
| 21 | 27.172 | d21 | air |  |
| 22 | 61.152 | 2.18 | 1.834 / 37.2 | element 12 |
| 23 | 89.037 | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | -3.57241E-07 | -1.28579E-09 | -4.62925E-13 | 2.10167E-15 | -8.40703E-19 |
| 4 | 0 | 1.35466E-06 | -3.99618E-10 | -3.00824E-13 | -8.25139E-17 | 5.22754E-18 |
| 10 | 0 | -3.70891E-07 | -3.86537E-09 | 2.49758E-12 | -5.53705E-14 | -8.52614E-16 |
| 11 | 0 | -2.01512E-06 | -2.13755E-09 | -1.78457E-11 | -1.4581E-13 | 2.56989E-16 |
| 16 | 0 | -5.99353E-06 | 1.55071E-08 | 1.14805E-10 | -2.53371E-13 | 1.86211E-14 |
| 17 | 0 | 6.58617E-06 | 2.82848E-08 | -2.14273E-10 | 3.26866E-12 | 5.59603E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 56.8 | mm | 0.227 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38 | mm | 0.152 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 13.52 deg, position 1 | 13.66 | mm | 0.273 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 137 | mm | 0.548 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 55.53 | mm | 0.222 | printed | TABLE-US-00003 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 5.69 deg, position 2 | 13.66 | mm | 0.273 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 241.19 | mm | 0.965 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 69.48 | mm | 0.278 | printed | TABLE-US-00003 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 3.24 deg, position 3 | 13.66 | mm | 0.273 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, aspheric
  terms.
- **Doubtful value** `ih_1` (calculated 13.3839): the printed height is that without distortion.
