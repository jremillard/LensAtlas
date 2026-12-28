# Zoom lens, 16 elements, 4.25 to 106.25 mm, f/1.6 to 2.5

- lens: US10133042B2/data-4
- source: US10133042B2
- example: Numerical Data 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.25 to 106.25
- f_number: 1.6 to 2.5
- half_field_deg: 32.71 to 1.62
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 16 elements and 4 aspheric surfaces. The focal length is 4.25 to 106.25
mm at f/1.6 to 2.5, with a half field of 32.71 to 1.62 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d7 | d15 | d20 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 4.25 | 1.6 | 32.71 | 0.6 | 33.23 | 7.88 | 0.6 |
| 2 | 31.96 | 2.1 | 5.36 | 29.83 | 10.04 | 2.81 | 5.67 |
| 3 | 106.25 | 2.5 | 1.62 | 38.42 | 4.95 | 6.05 | 2.43 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 84.334 | 1.25 | 1.84666 / 23.9 | element 1 |
| 2 | 46.682 | 5.31 | 1.59522 / 67.7 | element 2 |
| 3 | 389.475 | 0.1 | air |  |
| 4 | 53.343 | 4.25 | 1.59522 / 67.7 | element 3 |
| 5 | 375.565 | 0.1 | air |  |
| 6 | 40.115 | 2.81 | 1.59522 / 67.7 | element 4 |
| 7 | 68.85 | d7 | air |  |
| 8 | 72.907 | 0.45 | 2.001 / 29.1 | element 5 |
| 9 | 7.84 | 2.38 | air |  |
| 10 | -21.115 | 1.84 | 1.92286 / 18.9 | element 6 |
| 11 | -6.506 | 0.4 | 2.001 / 29.1 | element 7 |
| 12 | 33.665 | 0.99 | air |  |
| 13 | 21.718 | 1.98 | 1.92286 / 18.9 | element 8 |
| 14 | -36.528 | 0.4 | 2.001 / 29.1 | element 9 |
| 15 | -1102.823 | d15 | air |  |
| 16 | infinity | 1 | air | stop |
| 17 | 11.172 | 5.2 | 1.76802 / 49.2 | element 10, asphere |
| 18 | -107.146 | 0.15 | air | asphere |
| 19 | 17.772 | 0.55 | 1.95375 / 32.3 | element 11 |
| 20 | 8.91 | d20 | air |  |
| 21 | 13.136 | 4.06 | 1.6935 / 53.2 | element 12, asphere |
| 22 | -14.003 | 0.5 | 2.10205 / 16.8 | element 13 |
| 23 | -24.078 | d23 | air |  |
| 24 | 33.041 | 0.5 | 1.7725 / 49.6 | element 14 |
| 25 | 8.446 | 11.28 | air |  |
| 26 | 12.478 | 0.5 | 2.10205 / 16.8 | element 15 |
| 27 | 11.788 | 1.92 | 1.6935 / 53.2 | element 16 |
| 28 | -64.457 | 4.3 | air | asphere |
| 29 | infinity | 1.44 | 1.51633 / 64.1 |  |
| 30 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 17 | -0.685314 | 4.886E-07 | 1.75062E-08 | 6.87319E-10 | -6.78625E-12 |
| 18 | -25.638 | 4.34115E-05 | -1.6223E-07 | 0 | 0 |
| 21 | -0.999808 | 6.77253E-06 | -3.01779E-08 | 1.6636E-09 | 0 |
| 28 | -1.57848 | -5.19192E-05 | 4.40893E-07 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.25 | mm | 0.017 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 5.75 | mm | 0.023 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 32.71 deg, position 1 | 2.73 | mm | 0.0546 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 31.96 | mm | 0.128 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 5.75 | mm | 0.023 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 5.36 deg, position 2 | 3 | mm | 0.06 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 106.25 | mm | 0.425 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 5.75 | mm | 0.0531 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 1.62 deg, position 3 | 3 | mm | 0.06 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih_1` (calculated 2.50609): the printed height is that without distortion.
