# Zoom lens, 12 elements, 24.72 to 82.99 mm, f/4.12

- lens: US10802249B2/embodiment-2
- source: US10802249B2
- example: Numerical Embodiment 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.72 to 82.99
- f_number: 4.12
- half_field_deg: 41.19 to 14.61
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including same". It has 12 elements and 5 aspheric surfaces. The focal length is 24.72 to 82.99 mm
at f/4.12, with a half field of 41.19 to 14.61 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d2 | d8 | d13 | d15 | d18 | d20 | d24 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 24.72 | 4.12 | 41.19 | 0.7 | 29.39 | 2.43 | 4.5 | 1.9 | 11.24 | 13.5 |
| 2 | 44.55 | 4.12 | 25.9 | 18.27 | 11.54 | 4.17 | 2.76 | 2.96 | 10.17 | 27.08 |
| 3 | 82.99 | 4.12 | 14.61 | 38.44 | 2.19 | 5.83 | 1.1 | 1.19 | 11.95 | 51.57 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 73.104 | 5.56 | 1.59282 / 68.6 | element 1 |
| 2 | 458.385 | d2 | air |  |
| 3 | 80.59 | 1.4 | 1.85135 / 40.1 | element 2, asphere |
| 4 | 17.527 | 10.01 | air |  |
| 5 | -69.205 | 1 | 1.53775 / 74.7 | element 3 |
| 6 | 55.753 | 0.55 | air |  |
| 7 | 37.21 | 4.09 | 1.84666 / 23.8 | element 4 |
| 8 | 176.387 | d8 | air |  |
| 9 | infinity | 0.3 | air | stop |
| 10 | 17.464 | 7.51 | 1.59201 / 67 | element 5, asphere |
| 11 | -40.412 | 2.12 | air | asphere |
| 12 | -108.38 | 0.8 | 1.58267 / 46.4 | element 6 |
| 13 | 15.625 | d13 | air |  |
| 14 | 24.623 | 4.89 | 1.4971 / 81.6 | element 7 |
| 15 | -33.199 | d15 | air | asphere |
| 16 | -52.774 | 4.22 | 1.72916 / 54.7 | element 8 |
| 17 | -14.579 | 1 | 2.00069 / 25.5 | element 9 |
| 18 | -23.425 | d18 | air |  |
| 19 | 55.556 | 0.8 | 1.90043 / 37.4 | element 10 |
| 20 | 20.873 | d20 | air |  |
| 21 | -25.21 | 1.6 | 1.62263 / 58.2 | element 11 |
| 22 | -87.548 | 0.15 | air | asphere |
| 23 | 356.691 | 4.32 | 1.92286 / 20.9 | element 12 |
| 24 | -58.359 | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 8.706E-07 | -3.30664E-09 | 8.10284E-12 | -8.21623E-15 |
| 10 | 0 | -1.32652E-05 | -3.3089E-08 | 7.98028E-11 | -1.14761E-12 |
| 11 | 0 | 2.53653E-05 | -6.23597E-08 | 1.5623E-10 | -4.8082E-13 |
| 15 | 0 | 2.12233E-05 | 4.34439E-08 | -9.56978E-11 | -1.80826E-13 |
| 22 | 0 | -5.39899E-06 | 4.73439E-10 | -2.94271E-11 | -3.65857E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.72 | mm | 0.0989 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 13.5 | mm | 0.054 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.19 deg, position 1 | 21.64 | mm | 0.433 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 44.55 | mm | 0.178 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 27.08 | mm | 0.108 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 25.9 deg, position 2 | 21.64 | mm | 0.433 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 82.99 | mm | 0.332 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 51.57 | mm | 0.206 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 14.61 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `ih_1` (calculated 20.5631), `ih_2` (calculated 22.2255): the printed height
  is that without distortion.
