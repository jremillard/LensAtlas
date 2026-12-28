# Zoom lens, 21 elements, 20 to 50 mm, f/2.8

- lens: US12742952B2/example-4
- source: US12742952B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 21
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 20 to 50
- f_number: 2.8
- half_field_deg: 49.24 to 24.89
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus". It has
21 elements and 2 aspheric surfaces. The focal length is 20 to 50 mm at f/2.8, with a half field of
49.24 to 24.89 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 21.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d13 | d20 | d23 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 20 | 2.8 | 49.24 | 1.4 | 27.55 | 3.22 | 19.88 |
| 2 | 35 | 2.8 | 33.54 | 32.07 | 2.5 | 9.07 | 8.41 |
| 3 | 50 | 2.8 | 24.89 | 46.95 | 1.3 | 1.3 | 2.5 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 140.631 | 2.5 | 1.788 / 47.4 | element 1, asphere |
| 2 | 32.127 | 22.27 | air |  |
| 3 | -100.348 | 1.8 | 1.76385 / 48.5 | element 2 |
| 4 | 63.071 | 14.38 | air |  |
| 5 | 102.236 | 6.66 | 1.84666 / 23.8 | element 3 |
| 6 | -683.65 | 1.5 | air |  |
| 7 | -712.237 | 6.88 | 1.497 / 81.5 | element 4 |
| 8 | -85.591 | 12.43 | air |  |
| 9 | 100.739 | 1.7 | 1.84666 / 23.8 | element 5 |
| 10 | 45.367 | 14.71 | 1.497 / 81.5 | element 6 |
| 11 | -71.355 | 0.2 | air |  |
| 12 | 67.922 | 4.78 | 1.618 / 63.3 | element 7 |
| 13 | 174.918 | d13 | air |  |
| 14 | 142.466 | 1.1 | 1.603 / 65.4 | element 8 |
| 15 | 51.304 | 2.19 | air |  |
| 16 | 130.629 | 1.1 | 1.804 / 46.5 | element 9 |
| 17 | 26.164 | 3.74 | 1.7783 / 23.9 | element 10 |
| 18 | 60.029 | 5.22 | air |  |
| 19 | -41.502 | 1.1 | 1.76385 / 48.5 | element 11 |
| 20 | -90.207 | d20 | air |  |
| 21 | infinity | 2.5 | air | stop |
| 22 | -133.987 | 1.4 | 1.43875 / 94.7 | element 12 |
| 23 | 315.711 | d23 | air |  |
| 24 | 45.595 | 4.14 | 1.79952 / 42.2 | element 13 |
| 25 | 322.587 | d25 | air | asphere |
| 26 | 58.226 | 4.31 | 1.552 / 70.7 | element 14 |
| 27 | -502.728 | 3.5 | air |  |
| 28 | 84.037 | 1.2 | 2.001 / 29.1 | element 15 |
| 29 | 33.108 | 9.61 | 1.43875 / 94.7 | element 16 |
| 30 | -47.53 | 0.45 | air |  |
| 31 | 66.004 | 8.4 | 1.8081 / 22.8 | element 17 |
| 32 | -37.368 | 1.2 | 2.001 / 29.1 | element 18 |
| 33 | 281.976 | 0.2 | air |  |
| 34 | 64.942 | 1.1 | 2.001 / 29.1 | element 19 |
| 35 | 22.286 | 5.63 | 1.497 / 81.5 | element 20 |
| 36 | 47.955 | 2.1 | air |  |
| 37 | 32.521 | 4.36 | 1.497 / 81.5 | element 21 |
| 38 | 65.368 | 20 | air |  |
| 39 | infinity | 2.8 | 1.51633 / 64.1 |  |
| 40 | infinity | 27.18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 1.46115E-06 | 9.22179E-10 | -2.83217E-12 | 4.02836E-15 | -3.14659E-18 | 1.3001E-21 | -2.20972E-25 |
| 25 | 0 | 3.51579E-06 | 2.91886E-10 | 1.72212E-13 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 20 | mm | 0.08 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 49.03 | mm | 0.196 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 49.24 deg, position 1 | 23.2 | mm | 0.464 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 35 | mm | 0.14 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 49.03 | mm | 0.196 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 33.54 deg, position 2 | 23.2 | mm | 0.464 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 50 | mm | 0.2 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 49.03 | mm | 0.196 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 24.89 deg, position 3 | 23.2 | mm | 0.464 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `ih_1` (calculated 21.9689), `ih_2` (calculated 24.3545), `ih_3` (calculated
  24.451): the printed height is that without distortion.
