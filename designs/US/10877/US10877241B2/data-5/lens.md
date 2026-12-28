# Zoom lens, 19 elements, 72.1 to 195 mm, f/2.89

- lens: US10877241B2/data-5
- source: US10877241B2
- example: Numerical Data 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 19
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 72.1 to 195
- f_number: 2.89
- half_field_deg: 16.7 to 6.33
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus". It has
19 elements and 4 aspheric surfaces. The focal length is 72.1 to 195 mm at f/2.89, with a half field
of 16.7 to 6.33 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d11 | d14 | d17 | d26 | d29 | d34 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 72.1 | 2.89 | 16.7 | 6.17 | 7.46 | 6.45 | 7.57 | 11.52 | 15.07 | 9.5 |
| 2 | 118.62 | 2.89 | 10.34 | 39.95 | 5.69 | 9.59 | 4.43 | 7.3 | 15.39 | 15.17 |
| 3 | 195 | 2.89 | 6.33 | 62.44 | 2.18 | 12.63 | 1.39 | 1 | 19.86 | 20.51 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 102.81 | 8.12 | 1.497 / 81.5 | element 1 |
| 2 | 962.108 | 0.2 | air |  |
| 3 | 99.499 | 2.7 | 1.6134 / 44.3 | element 2 |
| 4 | 51.536 | 0.1 | air |  |
| 5 | 51.757 | 12.23 | 1.43875 / 94.7 | element 3 |
| 6 | 877.113 | d6 | air |  |
| 7 | -405.163 | 1.4 | 1.59522 / 67.7 | element 4 |
| 8 | 52.382 | 4.68 | air |  |
| 9 | -69.233 | 1.4 | 1.56732 / 42.8 | element 5 |
| 10 | 57.11 | 3.79 | 1.85478 / 24.8 | element 6 |
| 11 | 612.471 | d11 | air |  |
| 12 | infinity | 1 | air | stop |
| 13 | 68.751 | 6.95 | 1.43875 / 94.7 | element 7 |
| 14 | -54.332 | d14 | air |  |
| 15 | -39.079 | 1.5 | 1.816 / 46.6 | element 8 |
| 16 | 59.546 | 4.12 | 2.00069 / 25.5 | element 9 |
| 17 | -202.953 | d17 | air |  |
| 18 | 119.989 | 1.4 | 1.84666 / 23.8 | element 10 |
| 19 | 62.71 | 0.15 | air |  |
| 20 | 36.102 | 9.03 | 1.48749 / 70.2 | element 11 |
| 21 | -41.91 | 1.4 | 1.6668 / 33 | element 12 |
| 22 | 64.8 | 0.15 | air |  |
| 23 | 36.722 | 9.32 | 1.48749 / 70.2 | element 13 |
| 24 | -66.62 | 0.15 | air |  |
| 25 | 38.106 | 6.8 | 1.58313 / 59.4 | element 14, asphere |
| 26 | -110.952 | d26 | air | asphere |
| 27 | 101.192 | 2.37 | 1.80518 / 25.4 | element 15 |
| 28 | 474.008 | 1.2 | 1.804 / 46.5 | element 16 |
| 29 | 24.082 | d29 | air |  |
| 30 | -307.903 | 1.6 | 1.76385 / 48.5 | element 17 |
| 31 | 36.156 | 10.16 | 1.72047 / 34.7 | element 18 |
| 32 | -50.316 | 4.56 | air |  |
| 33 | -20.989 | 2 | 1.58913 / 61.1 | element 19, asphere |
| 34 | -56.517 | d34 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 25 | 0 | -4.96331E-06 | -6.79898E-09 | 6.89175E-13 | -1.69107E-14 |
| 26 | 0 | 6.32053E-06 | -5.35102E-09 | 9.97561E-12 | -5.18592E-15 |
| 33 | -0.695822 | 2.6484E-06 | -3.73518E-09 | 2.1953E-11 | -9.36425E-14 |
| 34 | 0 | -7.49418E-06 | 2.68983E-09 | -6.11648E-12 | -2.13251E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 72.1 | mm | 0.288 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 9.5 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 16.7 deg, position 1 | 21.64 | mm | 0.433 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 118.62 | mm | 0.474 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 15.17 | mm | 0.0607 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 10.34 deg, position 2 | 21.64 | mm | 0.433 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 195 | mm | 0.78 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 20.51 | mm | 0.0975 | printed | TABLE-US-00005 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 6.33 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_2` (calculated 22.0941): the printed height is that without distortion.
