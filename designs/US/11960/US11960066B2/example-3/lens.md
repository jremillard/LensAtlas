# Zoom lens, 20 elements, 24.97 to 232.79 mm, f/4.12 to 6.4

- lens: US11960066B2/example-3
- source: US11960066B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 20
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.97 to 232.79
- f_number: 4.12 to 6.4
- half_field_deg: 41.55 to 5.03
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus". It has
20 elements and 2 aspheric surfaces. The focal length is 24.97 to 232.79 mm at f/4.12 to 6.4, with a
half field of 41.55 to 5.03 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d12 | d23 | d28 | d31 | d34 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 24.97 | 4.12 | 41.55 | 1.35 | 24.6 | 8.41 | 4.31 | 15.11 | 12.99 |
| 2 | 85.37 | 5.66 | 13.5 | 33.29 | 10.03 | 2.97 | 4.1 | 15.31 | 41.24 |
| 3 | 232.79 | 6.4 | 5.03 | 61.98 | 2.26 | 0.95 | 1.33 | 18.09 | 52.16 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 137.13 | 1.85 | 2.001 / 29.1 | element 1 |
| 2 | 77.212 | 8 | 1.497 / 81.5 | element 2 |
| 3 | -576.767 | 0.15 | air |  |
| 4 | 73.139 | 6 | 1.618 / 63.4 | element 3 |
| 5 | 640.146 | d5 | air |  |
| 6 | 234.39 | 1.46 | 1.8515 / 40.8 | element 4 |
| 7 | 24.687 | 4.95 | air |  |
| 8 | -64.697 | 1.22 | 1.788 / 47.4 | element 5 |
| 9 | 26.551 | 4.64 | 1.89286 / 20.4 | element 6 |
| 10 | -188.141 | 1.53 | air |  |
| 11 | -35.617 | 1.13 | 1.7725 / 49.6 | element 7 |
| 12 | -122.937 | d12 | air |  |
| 13 | infinity | 0.4 | air | stop |
| 14 | 26.891 | 4.07 | 1.762 / 40.1 | element 8 |
| 15 | -1337.44 | 0.15 | air |  |
| 16 | 37.497 | 4.63 | 1.56732 / 42.8 | element 9 |
| 17 | -38.643 | 0.82 | 1.834 / 37.2 | element 10 |
| 18 | 29.821 | 2.75 | air |  |
| 19 | 33.11 | 0.8 | 2.00069 / 25.5 | element 11 |
| 20 | 17.901 | 4.35 | 1.72 / 43.7 | element 12 |
| 21 | -296.974 | 2.63 | air |  |
| 22 | -27.276 | 0.8 | 1.90366 / 31.3 | element 13 |
| 23 | -70.6 | d23 | air |  |
| 24 | 32.376 | 5.72 | 1.497 / 81.5 | element 14, asphere |
| 25 | -39.478 | 0.15 | air | asphere |
| 26 | 826.864 | 1.4 | 1.85478 / 24.8 | element 15 |
| 27 | 141.19 | 5.28 | 1.59282 / 68.6 | element 16 |
| 28 | -31.712 | d28 | air |  |
| 29 | 83.236 | 2.37 | 1.6398 / 34.5 | element 17 |
| 30 | -217.841 | 1 | 1.63854 / 55.4 | element 18 |
| 31 | 23.212 | d31 | air |  |
| 32 | -46.541 | 1.32 | 1.7725 / 49.6 | element 19 |
| 33 | 79.652 | 4.36 | 1.84666 / 23.8 | element 20 |
| 34 | -121.577 | d34 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 24 | 0 | -1.47986E-05 | 4.76484E-08 | 0 | 0 | 0 |
| 25 | 0 | 2.38781E-05 | 3.36467E-08 | -1.25459E-10 | 1.78308E-12 | -5.29676E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.97 | mm | 0.0999 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 12.99 | mm | 0.052 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.55 deg, position 1 | 19.45 | mm | 0.389 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 85.37 | mm | 0.341 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 41.24 | mm | 0.165 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 232.79 | mm | 0.931 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 52.16 | mm | 0.209 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
