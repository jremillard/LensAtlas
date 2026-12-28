# Zoom lens, 12 elements, 24.71 to 67.99 mm, f/4.12

- lens: US10802249B2/embodiment-1
- source: US10802249B2
- example: Numerical Embodiment 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.71 to 67.99
- f_number: 4.12
- half_field_deg: 41.2 to 17.65
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including same". It has 12 elements and 4 aspheric surfaces. The focal length is 24.71 to 67.99 mm
at f/4.12, with a half field of 41.2 to 17.65 degrees. The table gives 3 positions.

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
| 1 | 24.71 | 4.12 | 41.2 | 0.7 | 23.13 | 2.33 | 3.65 | 1.99 | 11.67 | 11.49 |
| 2 | 39.34 | 4.12 | 28.81 | 11.1 | 10.84 | 3.41 | 2.57 | 2.08 | 11.58 | 21.44 |
| 3 | 67.99 | 4.12 | 17.65 | 24.09 | 2 | 4.99 | 0.99 | 1.2 | 12.47 | 39.53 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 59.366 | 4.85 | 1.72916 / 54.7 | element 1 |
| 2 | 264.531 | d2 | air |  |
| 3 | 81.694 | 1.4 | 1.90043 / 37.4 | element 2 |
| 4 | 16.034 | 8.92 | air |  |
| 5 | -102.984 | 1 | 1.59522 / 67.7 | element 3 |
| 6 | 37.985 | 0.5 | air |  |
| 7 | 31.566 | 3.89 | 2.00069 / 25.5 | element 4 |
| 8 | 136.147 | d8 | air |  |
| 9 | infinity | 1 | air | stop |
| 10 | 16.022 | 6.42 | 1.58313 / 59.5 | element 5, asphere |
| 11 | -32.008 | 0.81 | air | asphere |
| 12 | -64.027 | 0.8 | 1.53172 / 48.8 | element 6 |
| 13 | 14.474 | d13 | air |  |
| 14 | 23.234 | 4.16 | 1.4971 / 81.6 | element 7 |
| 15 | -31.33 | d15 | air | asphere |
| 16 | -70.257 | 4.36 | 1.6935 / 53.2 | element 8 |
| 17 | -12.679 | 1 | 2.00069 / 25.5 | element 9 |
| 18 | -20.377 | d18 | air |  |
| 19 | 59.904 | 0.8 | 1.95375 / 32.3 | element 10 |
| 20 | 18.402 | d20 | air |  |
| 21 | -19.606 | 1.6 | 1.58313 / 59.4 | element 11 |
| 22 | -60.776 | 0.15 | air | asphere |
| 23 | -838.394 | 5.02 | 1.92286 / 20.9 | element 12 |
| 24 | -41.738 | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 0 | -1.39681E-05 | -9.946E-09 | -4.32812E-10 | 2.18825E-12 |
| 11 | 0 | 4.258E-05 | -1.32388E-07 | 4.29502E-10 | 2.79238E-13 |
| 15 | 0 | 2.56431E-05 | 1.30909E-07 | -1.51007E-09 | 7.72682E-12 |
| 22 | 0 | -8.00112E-06 | -7.13984E-09 | 2.00109E-11 | -2.96168E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.71 | mm | 0.0988 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 11.49 | mm | 0.046 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.2 deg, position 1 | 21.64 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 39.34 | mm | 0.157 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 21.44 | mm | 0.0858 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 28.81 deg, position 2 | 21.64 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 67.99 | mm | 0.272 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 39.53 | mm | 0.158 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 17.65 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `ih_1` (calculated 20.8433), `ih_2` (calculated 22.2045): the printed height
  is that without distortion.
