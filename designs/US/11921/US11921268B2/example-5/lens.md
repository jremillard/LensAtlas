# Zoom lens, 22 elements, 45.23 to 137.91 mm, f/2.25

- lens: US11921268B2/example-5
- source: US11921268B2
- example: Numerical Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 22
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 45.23 to 137.91
- f_number: 2.25
- half_field_deg: 25.57 to 8.92
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus". It has
22 elements and one aspheric surface. The focal length is 45.23 to 137.91 mm at f/2.25, with a half
field of 25.57 to 8.92 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 24.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d14 | d21 | d23 | d26 | d39 |
|---|---|---|---|---|---|---|---|---|
| 1 | 45.23 | 2.25 | 25.57 | 1.2 | 31.99 | 9.43 | 19.42 | 50.43 |
| 2 | 73.42 | 2.25 | 16.42 | 25.98 | 6.62 | 15.63 | 12.31 | 51.93 |
| 3 | 137.91 | 2.25 | 8.92 | 50.76 | 6.21 | 0.69 | 1.38 | 53.43 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5000 | 6.73 | 1.51633 / 64.1 | element 1 |
| 2 | -218.952 | 0.2 | air |  |
| 3 | -468.83 | 3 | 1.64 / 60.1 | element 2 |
| 4 | 155.55 | 28.09 | air |  |
| 5 | -137.297 | 2.4 | 1.64 / 60.1 | element 3 |
| 6 | 118.842 | 4.35 | 1.84666 / 23.8 | element 4 |
| 7 | 291.662 | 3.53 | air |  |
| 8 | 490.312 | 8.33 | 1.497 / 81.5 | element 5 |
| 9 | -116.379 | 0.3 | air |  |
| 10 | 161.958 | 2.5 | 1.84666 / 23.8 | element 6 |
| 11 | 76.635 | 13.18 | 1.497 / 81.5 | element 7 |
| 12 | -245.077 | 0.3 | air |  |
| 13 | 73.695 | 9.68 | 1.713 / 53.9 | element 8 |
| 14 | 365.649 | d14 | air |  |
| 15 | 322.974 | 1.5 | 1.53775 / 74.7 | element 9 |
| 16 | 40.58 | 5.87 | air |  |
| 17 | -233.323 | 1.5 | 1.65412 / 39.7 | element 10 |
| 18 | 44.662 | 4.66 | 1.8081 / 22.8 | element 11 |
| 19 | 217.058 | 4.42 | air |  |
| 20 | -51.734 | 1.5 | 1.72 / 46 | element 12 |
| 21 | -172.075 | d21 | air |  |
| 22 | -97.322 | 1.5 | 1.497 / 81.5 | element 13 |
| 23 | infinity | d23 | air |  |
| 24 | infinity | 3.14 | air | stop |
| 25 | 83.451 | 5.77 | 1.95375 / 32.3 | element 14 |
| 26 | -376.283 | d26 | air | asphere |
| 27 | 60.853 | 8.41 | 1.43875 / 94.7 | element 15 |
| 28 | -131.467 | 0.29 | air |  |
| 29 | 155.251 | 1.5 | 1.80518 / 25.4 | element 16 |
| 30 | 29.779 | 9.9 | 1.53775 / 74.7 | element 17 |
| 31 | 324.275 | 10.58 | air |  |
| 32 | 511.524 | 6.4 | 1.8061 / 40.9 | element 18 |
| 33 | -41.253 | 1.1 | 1.95375 / 32.3 | element 19 |
| 34 | -152.289 | 3.78 | air |  |
| 35 | 69.653 | 13.97 | 1.89286 / 20.4 | element 20 |
| 36 | -32.235 | 1.1 | 1.85478 / 24.8 | element 21 |
| 37 | 36.547 | 4.68 | air |  |
| 38 | 71.131 | 3.23 | 1.53172 / 48.8 | element 22 |
| 39 | 997.399 | d39 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 26 | 0 | 1.01077E-06 | -2.22549E-11 | 7.93069E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 45.23 | mm | 0.181 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 50.43 | mm | 0.202 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 25.57 deg, position 1 | 21.64 | mm | 0.433 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 73.42 | mm | 0.294 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 51.93 | mm | 0.208 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 16.42 deg, position 2 | 21.64 | mm | 0.433 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 137.91 | mm | 0.552 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 53.43 | mm | 0.214 | printed | TABLE-US-00005 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 8.92 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, conic
  constants.
- **Doubtful values** `ih_1` (calculated 20.8088), `ih_2` (calculated 22.3025), `ih_3` (calculated
  22.7701): the printed height is that without distortion.
