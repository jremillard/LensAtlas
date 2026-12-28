# Zoom lens, 16 elements, 11.33 to 23.28 mm, f/4.12

- lens: US9684155B2/example-1
- source: US9684155B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 11.33 to 23.28
- f_number: 4.12
- half_field_deg: 62.36 to 42.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Optical system and image pickup apparatus
including the same". It has 16 elements and 4 aspheric surfaces. The focal length is 11.33 to 23.28
mm at f/4.12, with a half field of 62.36 to 42.9 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d12 | d13 | d14 | d20 | d30 |
|---|---|---|---|---|---|---|---|---|
| 1 | 11.33 | 4.12 | 62.36 | 26.47 | 9.51 | 1.74 | 3.29 | 39.88 |
| 2 | 17.32 | 4.12 | 51.32 | 7.95 | 6.65 | 1.51 | 3.52 | 52.64 |
| 3 | 23.28 | 4.12 | 42.9 | 0.51 | 3.8 | 1.29 | 3.74 | 65.4 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 100.402 | 3.1 | 1.7725 / 49.6 | element 1, asphere |
| 2 | 32.787 | 10.7 | air |  |
| 3 | 42.207 | 3.2 | 1.58443 / 59.4 | element 2 |
| 4 | 20.133 | 10.96 | air | asphere |
| 5 | 100.037 | 2.6 | 1.85 / 40.3 | element 3 |
| 6 | 47.753 | 5.77 | air | asphere |
| 7 | 313.541 | 1.3 | 1.59522 / 67.7 | element 4 |
| 8 | 24.146 | 7.54 | air |  |
| 9 | -76.811 | 1.15 | 1.43875 / 94.9 | element 5 |
| 10 | 64.103 | 0.89 | air |  |
| 11 | 39.327 | 6.4 | 1.72047 / 34.7 | element 6 |
| 12 | -123.615 | d12 | air |  |
| 13 | infinity | d13 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | 20.914 | 1.1 | 2.001 / 29.1 | element 7 |
| 16 | 15.6 | 7.47 | 1.57501 / 41.5 | element 8 |
| 17 | -34.531 | 2.04 | air |  |
| 18 | -26.292 | 0.9 | 1.91082 / 35.3 | element 9 |
| 19 | 68.346 | 2.28 | 1.80518 / 25.4 | element 10 |
| 20 | -87.663 | d20 | air |  |
| 21 | infinity | 0 | air |  |
| 22 | 29.727 | 0.95 | 1.883 / 40.8 | element 11 |
| 23 | 14.164 | 6.33 | 1.51742 / 52.4 | element 12 |
| 24 | -97.092 | 0.95 | 1.83481 / 42.7 | element 13 |
| 25 | 117.819 | 0.15 | air |  |
| 26 | 22.677 | 6.42 | 1.497 / 81.5 | element 14 |
| 27 | -27.253 | 0.2 | air |  |
| 28 | -210.616 | 1.1 | 1.883 / 40.8 | element 15 |
| 29 | 16.507 | 7 | 1.58313 / 59.4 | element 16 |
| 30 | -89.025 | d30 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 5.07039E-06 | -3.66524E-09 | 2.14684E-12 | -1.59746E-16 | -3.49877E-19 | 1.41029E-22 |
| 4 | -3.08703 | 3.79875E-05 | -6.27286E-08 | 1.2997E-11 | 1.49707E-14 | 0 | 0 |
| 6 | 0 | 1.15171E-05 | -2.29358E-09 | 2.08815E-10 | -7.57344E-13 | 1.20672E-15 | 0 |
| 30 | 0 | 1.96961E-05 | 3.33943E-08 | 2.90343E-11 | -2.002E-13 | 7.23046E-15 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 11.33 | mm | 0.0453 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 39.88 | mm | 0.16 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 62.36 deg, position 1 | 21.64 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 17.32 | mm | 0.0693 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 52.64 | mm | 0.211 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 51.32 deg, position 2 | 21.64 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 23.28 | mm | 0.0931 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 65.4 | mm | 0.262 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 42.9 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, stop.
