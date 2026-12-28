# Zoom lens, 11 elements, 9 to 42.68 mm, f/2.06 to 4.12

- lens: US9678408B2/example-1
- source: US9678408B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9 to 42.68
- f_number: 2.06 to 4.12
- half_field_deg: 35.71 to 10.47
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 11 elements and 4 aspheric surfaces. The focal length is 9 to 42.68 mm
at f/2.06 to 4.12, with a half field of 35.71 to 10.47 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | d10 | d16 | d18 | d20 | d22 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 9 | 2.06 | 35.71 | 0.31 | 12.31 | 6.83 | 2.48 | 3.36 | 4.64 | 3 |
| 2 | 22.58 | 3.09 | 18.73 | 10.9 | 1.65 | 4.03 | 1.75 | 4.09 | 5.27 | 10.18 |
| 3 | 42.68 | 4.12 | 10.47 | 18.52 | 0.7 | 1.23 | 1.17 | 5.02 | 14.56 | 8.34 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 35.308 | 0.75 | 1.94595 / 18 | element 1 |
| 2 | 27.205 | 2.91 | 1.8042 / 46.5 | element 2 |
| 3 | 172.941 | d3 | air |  |
| 4 | 123.444 | 0.67 | 1.7725 / 49.6 | element 3 |
| 5 | 9.747 | 5.49 | air |  |
| 6 | -18.661 | 0.4 | 1.76802 / 49.2 | element 4, asphere |
| 7 | 261.996 | 0.12 | air |  |
| 8 | 54.636 | 1.15 | 1.95906 / 17.5 | element 5 |
| 9 | -95.03 | d9 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | 13.563 | 2.97 | 1.76802 / 49.2 | element 6, asphere |
| 12 | -60.092 | 0.1 | air | asphere |
| 13 | 14.068 | 1.95 | 1.83481 / 42.7 | element 7 |
| 14 | 74.969 | 0.45 | 1.85478 / 24.8 | element 8 |
| 15 | 8.737 | 2.6 | air |  |
| 16 | infinity | d16 | air |  |
| 17 | 15.255 | 4.55 | 1.497 / 81.5 | element 9 |
| 18 | -12.697 | d18 | air |  |
| 19 | -10.432 | 0.4 | 1.75521 / 52.4 | element 10 |
| 20 | 96.817 | d20 | air | asphere |
| 21 | 23.816 | 2.94 | 1.61469 / 52.8 | element 11 |
| 22 | -63.096 | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | -5.10955E-07 | -1.3669E-07 | -5.98879E-09 | 4.89476E-11 |
| 11 | 0 | -8.03559E-05 | 2.21434E-07 | 0 | 0 |
| 12 | 0 | 1.11462E-05 | 4.7815E-07 | 1.96917E-09 | -1.63267E-11 |
| 20 | 0 | 9.17733E-05 | 4.10444E-07 | -2.09626E-08 | 2.23093E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 3 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 35.71 deg, position 1 | 6.47 | mm | 0.129 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 22.58 | mm | 0.0903 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 10.18 | mm | 0.0407 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 18.73 deg, position 2 | 7.65 | mm | 0.153 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 42.68 | mm | 0.171 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 8.34 | mm | 0.0334 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 10.47 deg, position 3 | 7.89 | mm | 0.158 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_1` (calculated 5.60778): the printed height is that without distortion.
