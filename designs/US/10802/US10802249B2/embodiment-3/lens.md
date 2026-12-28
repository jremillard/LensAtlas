# Zoom lens, 12 elements, 24.71 to 67.99 mm, f/4.12

- lens: US10802249B2/embodiment-3
- source: US10802249B2
- example: Numerical Embodiment 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.71 to 67.99
- f_number: 4.12
- half_field_deg: 41.21 to 17.65
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including same". It has 12 elements and 5 aspheric surfaces. The focal length is 24.71 to 67.99 mm
at f/4.12, with a half field of 41.21 to 17.65 degrees. The table gives 3 positions.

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
| 1 | 24.71 | 4.12 | 41.21 | 0.7 | 20.61 | 2.2 | 3.26 | 3.1 | 12.99 | 7.69 |
| 2 | 39.2 | 4.12 | 28.89 | 10.68 | 9.64 | 3.24 | 2.23 | 2.89 | 13.2 | 17.6 |
| 3 | 67.99 | 4.12 | 17.65 | 23.47 | 2 | 4.47 | 0.99 | 1.19 | 14.89 | 35.47 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 58.432 | 4.48 | 1.804 / 46.6 | element 1 |
| 2 | 217.515 | d2 | air |  |
| 3 | 71.008 | 1.3 | 1.90043 / 37.4 | element 2 |
| 4 | 15.359 | 9.94 | air |  |
| 5 | -178.801 | 1 | 1.497 / 81.5 | element 3 |
| 6 | 33.045 | 0.49 | air |  |
| 7 | 27.565 | 2.64 | 2.00069 / 25.5 | element 4 |
| 8 | 60.146 | d8 | air |  |
| 9 | infinity | 0.3 | air | stop |
| 10 | 15.202 | 6.48 | 1.58313 / 59.5 | element 5, asphere |
| 11 | -31.166 | 0.72 | air | asphere |
| 12 | -77.075 | 0.8 | 1.6228 / 57 | element 6 |
| 13 | 14.758 | d13 | air |  |
| 14 | 22.925 | 4.38 | 1.4971 / 81.6 | element 7 |
| 15 | -31.451 | d15 | air | asphere |
| 16 | -73.189 | 4.5 | 1.72916 / 54.7 | element 8 |
| 17 | -12.078 | 1 | 2.00069 / 25.5 | element 9 |
| 18 | -20.348 | d18 | air |  |
| 19 | 42.266 | 0.8 | 2.001 / 29.1 | element 10 |
| 20 | 18.398 | d20 | air |  |
| 21 | -19.095 | 1.5 | 1.58313 / 59.5 | element 11, asphere |
| 22 | -232.858 | 0.15 | air | asphere |
| 23 | -1348.178 | 6.23 | 1.92286 / 20.9 | element 12 |
| 24 | -36.044 | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 0 | -1.68203E-05 | -7.09048E-10 | -7.56893E-10 | 5.08527E-12 |
| 11 | 0 | 4.89251E-05 | -1.42739E-07 | 2.54589E-10 | 3.45598E-12 |
| 15 | 0 | 2.6E-05 | 1.52119E-07 | -1.4025E-09 | 6.25646E-12 |
| 21 | 0 | 1.33765E-05 | -9.58993E-09 | 4.94112E-11 | 2.79758E-13 |
| 22 | 0 | 7.54582E-07 | -2.62611E-08 | 6.76732E-11 | -1.38692E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.71 | mm | 0.0988 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 7.69 | mm | 0.0308 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.21 deg, position 1 | 21.64 | mm | 0.433 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 39.2 | mm | 0.157 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 17.6 | mm | 0.0704 | printed | TABLE-US-00003 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 28.89 deg, position 2 | 21.64 | mm | 0.433 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 67.99 | mm | 0.272 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 35.47 | mm | 0.142 | printed | TABLE-US-00003 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 17.65 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `ih_1` (calculated 21.0652), `ih_2` (calculated 22.2197): the printed height
  is that without distortion.
