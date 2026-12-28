# Zoom lens, 12 elements, 28.84 to 60 mm, f/4.12

- lens: US11835698B2/example-3
- source: US11835698B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.84 to 60
- f_number: 4.12
- half_field_deg: 32.68 to 19.83
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus having
the same". It has 12 elements and 2 aspheric surfaces. The focal length is 28.84 to 60 mm at f/4.12,
with a half field of 32.68 to 19.83 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d12 | d18 | d20 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 28.84 | 4.12 | 32.68 | 51.44 | 12.65 | 0.99 | 15.44 | 19.7 |
| 2 | 33.2 | 4.12 | 31.82 | 38.63 | 12.07 | 1.93 | 14.88 | 21.65 |
| 3 | 60 | 4.12 | 19.83 | 3.1 | 6.2 | 5.63 | 13.06 | 35.51 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1261.978 | 1.75 | 1.83481 / 42.7 | element 1 |
| 2 | 29.403 | 8.02 | air |  |
| 3 | 33.753 | 3.48 | 1.92286 / 20.9 | element 2 |
| 4 | 47.518 | d4 | air |  |
| 5 | 435.648 | 1.3 | 1.84666 / 23.8 | element 3 |
| 6 | 88.348 | 2.28 | 1.883 / 40.8 | element 4 |
| 7 | -113.328 | 0.96 | air |  |
| 8 | 44.314 | 2.01 | 1.7725 / 49.6 | element 5 |
| 9 | 193.879 | 1.64 | air |  |
| 10 | 77.542 | 3.32 | 1.497 / 81.5 | element 6 |
| 11 | -42.143 | 1.15 | 1.744 / 44.8 | element 7 |
| 12 | 133.916 | d12 | air |  |
| 13 | infinity | 0.76 | air | stop |
| 14 | 33.973 | 1.15 | 1.6398 / 34.5 | element 8 |
| 15 | 14.53 | 6.17 | 1.497 / 81.5 | element 9 |
| 16 | -405.427 | 0.15 | air |  |
| 17 | 52.432 | 2.78 | 2.001 / 29.1 | element 10 |
| 18 | 299.093 | d18 | air |  |
| 19 | 37.718 | 0.75 | 1.54814 / 45.8 | element 11 |
| 20 | 13.807 | d20 | air |  |
| 21 | -27.13 | 2.3 | 1.5311 / 55.9 | element 12, asphere |
| 22 | -24.677 | 0.15 | air | asphere |
| 23 | infinity | 1 | 1.51633 / 64.1 |  |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 21 | 0 | 1.79444E-05 | 6.83669E-07 | -4.55763E-09 | 2.51149E-11 | -4.71818E-14 |
| 22 | 0 | 1.15444E-05 | 3.82825E-07 | -1.42844E-09 | 1.85804E-12 | 2.26883E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.84 | mm | 0.115 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 19.7 | mm | 0.0788 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 32.68 deg, position 1 | 18.5 | mm | 0.37 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 33.2 | mm | 0.133 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 21.65 | mm | 0.0866 | printed | TABLE-US-00003 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 31.82 deg, position 2 | 20.6 | mm | 0.412 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 60 | mm | 0.24 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 35.51 | mm | 0.142 | printed | TABLE-US-00003 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 19.83 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 16.4192), `ih_2` (calculated 18.8257), `ih_3` (calculated
  22.3181): the printed height is that without distortion.
