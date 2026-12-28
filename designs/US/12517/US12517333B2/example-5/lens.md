# Zoom lens, 9 elements, 20.61 to 48.5 mm, f/4.63 to 6.49

- lens: US12517333B2/example-5
- source: US12517333B2
- example: Numerical Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 20.61 to 48.5
- f_number: 4.63 to 6.49
- half_field_deg: 41.17 to 23.03
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus having
the same". It has 9 elements and 4 aspheric surfaces. The focal length is 20.61 to 48.5 mm at f/4.63
to 6.49, with a half field of 41.17 to 23.03 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d13 | d15 | d18 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 20.61 | 4.63 | 41.17 | 41.21 | 4.86 | 6.56 | 9.48 | 10.49 |
| 2 | 33.7 | 5.88 | 30.56 | 15.16 | 6.13 | 8.2 | 6.58 | 20.91 |
| 3 | 48.5 | 6.49 | 23.03 | 1.01 | 7.4 | 6.82 | 6.69 | 31.34 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 80.208 | 1.4 | 1.63854 / 55.4 | element 1 |
| 2 | 19.361 | 14.61 | air |  |
| 3 | -164.348 | 2.8 | 1.5311 / 55.9 | element 2, asphere |
| 4 | 253.136 | 0.15 | air | asphere |
| 5 | 38.801 | 2.51 | 1.92286 / 20.9 | element 3 |
| 6 | 55.307 | d6 | air |  |
| 7 | 21.105 | 4.44 | 1.91082 / 35.3 | element 4 |
| 8 | -157.113 | 0.1 | air |  |
| 9 | -95.832 | 4.01 | 1.85451 / 25.2 | element 5 |
| 10 | 15.464 | 0.27 | air |  |
| 11 | 20.249 | 2.55 | 1.6393 / 44.9 | element 6 |
| 12 | -54.619 | 1.98 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | -20.018 | 0.8 | 1.83481 / 42.7 | element 7 |
| 15 | -24.304 | d15 | air |  |
| 16 | infinity | 5.38 | air |  |
| 17 | -79.509 | 2.82 | 1.497 / 81.5 | element 8 |
| 18 | -23.407 | d18 | air |  |
| 19 | 106.844 | 3.57 | 1.5311 / 55.9 | element 9, asphere |
| 20 | 35.485 | d20 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | 8.19088E-06 | -4.23962E-08 | 4.87158E-11 | 2.634E-13 | -6.28278E-16 |
| 4 | -179.037 | 6.17666E-06 | -5.09905E-08 | 3.25197E-11 | 3.67841E-13 | -9.82139E-16 |
| 19 | 0 | -1.33629E-04 | 9.73781E-08 | 1.70352E-09 | -1.81236E-11 | 4.8154E-14 |
| 20 | 0 | -1.31273E-04 | 3.10386E-07 | 7.12932E-12 | -5.06314E-12 | 1.39234E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 20.61 | mm | 0.0824 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 10.49 | mm | 0.042 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.17 deg, position 1 | 18.02 | mm | 0.36 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 33.7 | mm | 0.135 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 20.91 | mm | 0.0836 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 30.56 deg, position 2 | 19.9 | mm | 0.398 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 48.5 | mm | 0.194 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 31.34 | mm | 0.125 | printed | TABLE-US-00005 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 23.03 deg, position 3 | 20.61 | mm | 0.412 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `ih_1` (calculated 15.5564), `ih_2` (calculated 19.2469): the printed height
  is that without distortion.
