# Zoom lens, 12 elements, 18.61 to 53.35 mm, f/3.56 to 5.87

- lens: US9874733B2/embodiment-3
- source: US9874733B2
- example: Embodiment 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.61 to 53.35
- f_number: 3.56 to 5.87
- half_field_deg: 36.28 to 14.36
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 12 elements and 5 aspheric surfaces. The focal length is 18.61 to 53.35
mm at f/3.56 to 5.87, with a half field of 36.28 to 14.36 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d16 | d19 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 18.61 | 3.56 | 36.28 | 37.19 | 2.6 | 8.93 | 35.08 |
| 2 | 34 | 4.54 | 21.89 | 11.56 | 6.71 | 4.82 | 50.06 |
| 3 | 53.35 | 5.87 | 14.36 | 1 | 10.08 | 1.45 | 69.16 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 77.227 | 1.2 | 1.60311 / 60.6 | element 1 |
| 2 | 14.538 | 7.67 | air |  |
| 3 | 57.781 | 1.8 | 1.52996 / 55.8 | element 2, asphere |
| 4 | 19.165 | 1.23 | air | asphere |
| 5 | 24.881 | 3.54 | 1.607 / 27 | element 3, asphere |
| 6 | 79.949 | d6 | air | asphere |
| 7 | 37.457 | 2.4 | 1.48749 / 70.2 | element 4 |
| 8 | -58.433 | 4.39 | air |  |
| 9 | -31.212 | 0.6 | 1.65844 / 50.9 | element 5 |
| 10 | 82.442 | 2.59 | air |  |
| 11 | 39.725 | 3.09 | 1.62523 / 36.6 | element 6 |
| 12 | -32.748 | 0.15 | air |  |
| 13 | 33.079 | 3.52 | 1.48749 / 70.2 | element 7 |
| 14 | -25.332 | 0.6 | 1.84666 / 23.8 | element 8 |
| 15 | -139.681 | 1 | air |  |
| 16 | infinity | d16 | air | stop |
| 17 | -95.354 | 0.6 | 1.6398 / 34.5 | element 9 |
| 18 | 11.175 | 3.12 | 1.68498 / 31.4 | element 10 |
| 19 | 49.778 | d19 | air |  |
| 20 | 211.111 | 1.7 | 1.52996 / 55.8 | element 11 |
| 21 | 202.405 | 0.52 | air | asphere |
| 22 | -350.662 | 2.11 | 1.51633 / 64.1 | element 12 |
| 23 | -32.135 | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 3.13499 | -1.47012E-05 | 5.83858E-07 | -6.3128E-09 | 2.60524E-11 | -3.2373E-14 |
| 4 | 0.320136 | -9.21092E-05 | 2.17424E-06 | -3.05025E-08 | 1.73686E-10 | -3.75407E-13 |
| 5 | 0 | -6.33227E-05 | 1.80297E-06 | -2.55764E-08 | 1.59451E-10 | -3.46621E-13 |
| 6 | 0 | -3.23085E-05 | 6.31488E-07 | -1.01132E-08 | 7.11828E-11 | -1.57187E-13 |
| 21 | 0 | 2.78895E-05 | 6.71425E-08 | -8.06438E-10 | 1.19632E-11 | -4.70458E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.61 | mm | 0.0744 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 35.08 | mm | 0.14 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 36.28 deg, position 1 | 13.66 | mm | 0.273 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 34 | mm | 0.136 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 50.06 | mm | 0.2 | printed | TABLE-US-00003 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 21.89 deg, position 2 | 13.66 | mm | 0.273 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 53.35 | mm | 0.213 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 69.16 | mm | 0.277 | printed | TABLE-US-00003 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 14.36 deg, position 3 | 13.66 | mm | 0.273 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_1` (calculated 12.9969): the printed height is that without distortion.
