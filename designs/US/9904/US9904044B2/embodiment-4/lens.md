# Zoom lens, 14 elements, 16.5 to 50 mm, f/3.26 to 4

- lens: US9904044B2/embodiment-4
- source: US9904044B2
- example: Numerical Embodiment 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.5 to 50
- f_number: 3.26 to 4
- half_field_deg: 41.89 to 16.49
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 14 elements and 3 aspheric surfaces. The focal length is 16.5 to 50 mm
at f/3.26 to 4, with a half field of 41.89 to 16.49 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 12 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d9 | d11 | d17 | d19 | d25 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 16.5 | 3.26 | 41.89 | 36.41 | 1.49 | 1.96 | 11.55 | 0.99 | 49.438581 |
| 2 | 35 | 3.58 | 22.92 | 8.5 | 7.21 | 24.15 | 8.42 | 4.13 | 49.448716 |
| 3 | 50 | 4 | 16.49 | 4.13 | 1.5 | 34.23 | 4.61 | 7.93 | 49.452969 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 158.682 | 2.7 | 1.48749 / 70.23 | element 1, asphere |
| 2 | 21.477 | 23.52 | air |  |
| 3 | -65.332 | 1.5 | 1.729157 / 54.68 | element 2 |
| 4 | 116.976 | 3.57 | air |  |
| 5 | 111.421 | 5.23 | 1.696797 / 55.53 | element 3 |
| 6 | -332.807 | d6 | air |  |
| 7 | 67.228 | 6.45 | 1.618 / 63.33 | element 4 |
| 8 | -38.833 | 1.35 | 1.8 / 29.84 | element 5 |
| 9 | -121.222 | d9 | air |  |
| 10 | 68.223 | 5.44 | 1.496999 / 81.54 | element 6, asphere |
| 11 | -49.716 | d11 | air |  |
| 12 | infinity | 1.67 | air | stop |
| 13 | -80.222 | 0.8 | 1.729157 / 54.68 | element 7 |
| 14 | 19.087 | 2.46 | 1.808095 / 22.76 | element 8 |
| 15 | 120.749 | 4.52 | air |  |
| 16 | -26.029 | 0.8 | 1.804 / 46.58 | element 9 |
| 17 | 403.345 | d17 | air |  |
| 18 | 82.237 | 6.17 | 1.496999 / 81.54 | element 10, asphere |
| 19 | -25.255 | d19 | air |  |
| 20 | 550.937 | 5.26 | 1.59522 / 67.74 | element 11 |
| 21 | -22.821 | 0.9 | 1.95375 / 32.32 | element 12 |
| 22 | -45.694 | 0.38 | air |  |
| 23 | 70.482 | 5.99 | 1.496999 / 81.54 | element 13 |
| 24 | -25.12 | 0.9 | 1.882997 / 40.76 | element 14 |
| 25 | -69.445 | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 2.99107 | 7.33965E-06 | -4.16481E-09 | 6.68382E-12 | -5.59885E-15 | 2.9087E-18 |
| 10 | 0 | -4.67248E-06 | 4.6501E-09 | -4.88533E-11 | 1.99102E-13 | -3.03795E-16 |
| 18 | 0 | 1.67124E-06 | 7.12145E-09 | -7.61635E-11 | 9.72722E-13 | -4.78927E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.5 | mm | 0.066 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 49.44 | mm | 0.198 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.89 deg, position 1 | 14.8 | mm | 0.296 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 35 | mm | 0.14 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 49.44 | mm | 0.198 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 22.92 deg, position 2 | 14.8 | mm | 0.296 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 50 | mm | 0.2 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 49.44 | mm | 0.198 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 16.49 deg, position 3 | 14.8 | mm | 0.296 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, conic constants.
- **Doubtful values** `ih_2` (calculated 15.4931), `ih_3` (calculated 15.4988): the printed height
  is that without distortion.
