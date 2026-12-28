# Zoom lens, 17 elements, 24.72 to 130.99 mm, f/4.08 to 4.12

- lens: US12663625B2/example-1
- source: US12663625B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.72 to 130.99
- f_number: 4.08 to 4.12
- half_field_deg: 37.84 to 9.38
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus". It has
17 elements and 4 aspheric surfaces. The focal length is 24.72 to 130.99 mm at f/4.08 to 4.12, with
a half field of 37.84 to 9.38 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d12 | d18 | d20 | d25 | d27 | d30 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 24.72 | 4.08 | 37.84 | 0.8 | 21.36 | 3.56 | 5.67 | 2.65 | 22.48 | 11.19 |
| 2 | 71 | 4.08 | 16.95 | 24.07 | 5.5 | 6.7 | 2.53 | 3.93 | 21.2 | 31.28 |
| 3 | 130.99 | 4.12 | 9.38 | 38.64 | 2.38 | 8.25 | 0.98 | 1.32 | 23.81 | 47.32 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 146.943 | 1.2 | 1.84666 / 23.8 | element 1 |
| 2 | 76.341 | 5.41 | 1.59522 / 67.7 | element 2 |
| 3 | 2763.932 | 0.15 | air |  |
| 4 | 65.022 | 4.64 | 1.59522 / 67.7 | element 3 |
| 5 | 417.392 | d5 | air |  |
| 6 | 120.904 | 0.95 | 1.883 / 40.8 | element 4 |
| 7 | 22.625 | 5.85 | air |  |
| 8 | -65.433 | 1.1 | 1.59522 / 67.7 | element 5 |
| 9 | 25.859 | 4.56 | 1.85478 / 24.8 | element 6 |
| 10 | -215.107 | 1 | air |  |
| 11 | -50.639 | 1 | 1.76385 / 48.5 | element 7 |
| 12 | 333.33 | d12 | air | asphere |
| 13 | infinity | 0.4 | air | stop |
| 14 | 45.875 | 2.83 | 2.00069 / 25.5 | element 8 |
| 15 | 8581.433 | 2.87 | air |  |
| 16 | 59.573 | 0.95 | 1.90366 / 31.3 | element 9 |
| 17 | 28.407 | 4.74 | 1.61772 / 49.8 | element 10 |
| 18 | -104.849 | d18 | air |  |
| 19 | -23.5 | 0.7 | 2.00069 / 25.5 | element 11, asphere |
| 20 | 3399.386 | d20 | air |  |
| 21 | 24.526 | 1.1 | 1.77047 / 29.7 | element 12 |
| 22 | 19.682 | 9.08 | 1.53775 / 74.7 | element 13 |
| 23 | -48.073 | 0.15 | air |  |
| 24 | 29.347 | 5.32 | 1.59522 / 67.7 | element 14, asphere |
| 25 | -67.001 | d25 | air | asphere |
| 26 | 67.84 | 0.9 | 1.72916 / 54.7 | element 15 |
| 27 | 25.927 | d27 | air |  |
| 28 | -26.737 | 0.9 | 1.6134 / 44.3 | element 16 |
| 29 | 241.157 | 4.41 | 1.92286 / 20.9 | element 17 |
| 30 | -60.028 | d30 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 12 | 0 | 2.05926E-06 | -6.49256E-09 | 1.43475E-10 | -8.63706E-13 | 1.72787E-15 |
| 19 | 0 | 1.16892E-05 | 2.31044E-09 | 1.65677E-10 | -1.0228E-12 | 2.0751E-15 |
| 24 | 0 | -1.45679E-05 | -5.25478E-09 | 2.83437E-11 | -1.22675E-12 | 3.90918E-15 |
| 25 | 0 | 2.4347E-05 | -7.8317E-09 | 1.13711E-10 | -1.3143E-12 | 6.33455E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.72 | mm | 0.0989 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 11.19 | mm | 0.0448 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 37.84 deg, position 1 | 19.2 | mm | 0.384 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 71 | mm | 0.284 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 31.28 | mm | 0.125 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 16.95 deg, position 2 | 21.64 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 130.99 | mm | 0.524 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 47.32 | mm | 0.189 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 9.38 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `ih_1` (calculated 17.2939), `ih_2` (calculated 22.7611), `ih_3` (calculated
  22.6505): the printed height is that without distortion.
