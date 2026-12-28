# Zoom lens, 14 elements, 11.3 to 17.46 mm, f/4.64 to 5.63

- lens: US9219864B2/embodiment-2
- source: US9219864B2
- example: Numerical Embodiment 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 11.3 to 17.46
- f_number: 4.64 to 5.63
- half_field_deg: 50.4 to 38.04
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 14 elements and 2 aspheric surfaces. The focal length is 11.3 to 17.46
mm at f/4.64 to 5.63, with a half field of 50.4 to 38.04 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d10 | d26 |
|---|---|---|---|---|---|
| 1 | 11.3 | 4.64 | 50.4 | 17.02 | 35.33 |
| 2 | 14.5 | 5.16 | 43.29 | 7.59 | 41.34 |
| 3 | 17.46 | 5.63 | 38.04 | 1.95 | 46.9 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 35.862 | 1.5 | 1.713 / 53.9 | element 1 |
| 2 | 23.31 | 0.5 | air |  |
| 3 | 23.414 | 3 | 1.52996 / 55.8 | element 2 |
| 4 | 14.722 | 12.57 | air | asphere |
| 5 | 123.956 | 0.85 | 1.7725 / 49.6 | element 3 |
| 6 | 11.755 | 7.12 | air |  |
| 7 | -18.676 | 0.86 | 1.497 / 81.5 | element 4 |
| 8 | -48.359 | 0.15 | air |  |
| 9 | 38.936 | 3.16 | 1.72047 / 34.7 | element 5 |
| 10 | -57.611 | d10 | air |  |
| 11 | -77.867 | 1.88 | 1.51633 / 64.1 | element 6 |
| 12 | -28.186 | 2 | air |  |
| 13 | 35.793 | 0.5 | 1.91082 / 35.3 | element 7 |
| 14 | 10.747 | 3.5 | 1.60342 / 38 | element 8 |
| 15 | -127.874 | 2.65 | air |  |
| 16 | infinity | 5.25 | air | stop |
| 17 | -43.766 | 0.5 | 1.83481 / 42.7 | element 9 |
| 18 | 15.565 | 3.61 | 1.64769 / 33.8 | element 10 |
| 19 | -36.147 | 0.1 | air |  |
| 20 | 19.132 | 4.54 | 1.43875 / 94.9 | element 11 |
| 21 | -21.137 | 1.36 | air |  |
| 22 | 70.757 | 0.7 | 1.91082 / 35.3 | element 12 |
| 23 | 39.269 | 5.44 | air |  |
| 24 | 980.927 | 0.7 | 1.91082 / 35.3 | element 13 |
| 25 | 18.36 | 5.37 | 1.55332 / 71.7 | element 14 |
| 26 | -23.613 | d26 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 4 | -0.475949 | -1.67479E-05 | -5.40616E-08 | -8.20153E-11 | -3.06075E-13 | 2.34339E-16 |
| 26 | 0 | 2.0827E-05 | 5.31382E-08 | 2.40645E-09 | -3.84097E-11 | 3.69188E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 11.3 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 35.33 | mm | 0.141 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 50.4 deg, position 1 | 13.66 | mm | 0.273 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 14.5 | mm | 0.058 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 41.34 | mm | 0.165 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 43.29 deg, position 2 | 13.66 | mm | 0.273 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 17.46 | mm | 0.0698 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 46.9 | mm | 0.188 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 38.04 deg, position 3 | 13.66 | mm | 0.273 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, aspheric terms.
- **Doubtful value** `ih_1` (calculated 13.222): the printed height is that without distortion.
