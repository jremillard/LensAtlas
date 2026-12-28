# Zoom lens, 14 elements, 4.2 to 40.22 mm, f/1.85 to 2.88

- lens: US8526117B2/example-3
- source: US8526117B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.2 to 40.22
- f_number: 1.85 to 2.88
- half_field_deg: 39.58 to 4.93
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus equipped
with zoom lens". It has 14 elements and 3 aspheric surfaces. The focal length is 4.2 to 40.22 mm at
f/1.85 to 2.88, with a half field of 39.58 to 4.93 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d13 | d14 | d20 | d23 | d26 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 4.2 | 1.85 | 39.58 | 1 | 17.23 | 16.79 | 2.3 | 4.82 | 4.64 |
| 2 | 16.34 | 2.62 | 11.99 | 14.64 | 5.79 | 9.64 | 7.25 | 7.49 | 1.96 |
| 3 | 40.22 | 2.88 | 4.93 | 19.43 | 2.5 | 2.5 | 12.89 | 7.51 | 1.94 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 48.994 | 1.3 | 1.84666 / 23.8 | element 1 |
| 2 | 25.651 | 6.99 | 1.51633 / 64.1 | element 2 |
| 3 | 198.766 | 0.15 | air |  |
| 4 | 25.18 | 3.75 | 1.804 / 46.6 | element 3 |
| 5 | 79.348 | d5 | air |  |
| 6 | 43.437 | 0.9 | 1.883 / 40.8 | element 4 |
| 7 | 6.99 | 3.91 | air |  |
| 8 | -44.516 | 0.9 | 1.83481 / 42.7 | element 5 |
| 9 | 50.833 | 1.31 | air |  |
| 10 | -25.066 | 0.8 | 1.83481 / 42.7 | element 6 |
| 11 | 46.783 | 0.15 | air |  |
| 12 | 23.694 | 2.41 | 1.94595 / 18 | element 7 |
| 13 | -76.15 | d13 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | 13.921 | 3.73 | 1.58313 / 59.4 | element 8, asphere |
| 16 | -25.124 | 2.68 | air | asphere |
| 17 | 41.073 | 0.8 | 1.84666 / 23.8 | element 9 |
| 18 | 11.433 | 0.19 | air |  |
| 19 | 12.399 | 3.44 | 1.48749 / 70.2 | element 10 |
| 20 | -13.946 | d20 | air |  |
| 21 | -18.249 | 1.13 | 1.84666 / 23.8 | element 11 |
| 22 | -9.454 | 0.7 | 1.58313 / 59.4 | element 12 |
| 23 | 10.505 | d23 | air | asphere |
| 24 | 15.363 | 3.8 | 1.713 / 53.9 | element 13 |
| 25 | -8.848 | 0.8 | 1.94595 / 18 | element 14 |
| 26 | -17.508 | d26 | air |  |
| 27 | infinity | 1.94 | 1.51633 / 64.1 |  |
| 28 | infinity | 1.97 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 15 | -0.4140449 | -3.68984E-05 | 5.18126E-07 | -1.71153E-10 |
| 16 | 0 | 1.23695E-04 | 3.46411E-07 | 0 |
| 23 | 0 | 4.29614E-05 | -1.03306E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.2 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 7.89 | mm | 0.0316 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 39.58 deg, position 1 | 3.47 | mm | 0.0694 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 16.34 | mm | 0.0654 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 5.21 | mm | 0.0208 | printed | TABLE-US-00003 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 11.99 deg, position 2 | 3.47 | mm | 0.0694 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 40.22 | mm | 0.161 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 5.19 | mm | 0.0208 | printed | TABLE-US-00003 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 4.93 deg, position 3 | 3.47 | mm | 0.0694 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_1` (calculated 3.31224): the printed height is that without distortion.
