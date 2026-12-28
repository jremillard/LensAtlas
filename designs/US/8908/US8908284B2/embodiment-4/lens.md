# Zoom lens, 17 elements, 16.48 to 117.7 mm, f/3.6 to 5.88

- lens: US8908284B2/embodiment-4
- source: US8908284B2
- example: Numerical Embodiment 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.48 to 117.7
- f_number: 3.6 to 5.88
- half_field_deg: 39.65 to 6.62
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and optical apparatus equipped with
zoom lens". It has 17 elements and 2 aspheric surfaces. The focal length is 16.48 to 117.7 mm at
f/3.6 to 5.88, with a half field of 39.65 to 6.62 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 19.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d12 | d14 | d16 | d22 | d25 | d31 | d35 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 16.48 | 3.6 | 39.65 | 1.2 | 23.64 | 4.83 | 3.83 | 1.8 | 6.36 | 12.83 | 0.517075 |
| 2 | 51.87 | 5.3 | 14.75 | 23.53 | 6.53 | 5.51 | 3.14 | 3.7 | 4.46 | 31.41 | 0.546869 |
| 3 | 117.7 | 5.88 | 6.62 | 42.9 | 0.7 | 6.88 | 1.77 | 4.96 | 3.2 | 41.68 | 0.534746 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 83.535 | 2 | 1.90366 / 31.3 | element 1 |
| 2 | 47.541 | 6.87 | 1.497 / 81.5 | element 2 |
| 3 | 293.619 | 0.15 | air |  |
| 4 | 50.546 | 5.91 | 1.60311 / 60.6 | element 3 |
| 5 | 367.087 | d5 | air |  |
| 6 | 196.599 | 1.2 | 1.83481 / 42.7 | element 4 |
| 7 | 14.115 | 7 | air |  |
| 8 | -41.713 | 0.9 | 1.804 / 46.6 | element 5 |
| 9 | 49.783 | 0.18 | air |  |
| 10 | 31.814 | 4.08 | 1.92286 / 20.9 | element 6 |
| 11 | -59.109 | 0.85 | 1.883 / 40.8 | element 7 |
| 12 | 209.378 | d12 | air |  |
| 13 | 48.273 | 1.52 | 1.804 / 46.6 | element 8 |
| 14 | -189.903 | d14 | air |  |
| 15 | -52.507 | 0.8 | 1.8 / 29.8 | element 9 |
| 16 | 127.536 | d16 | air |  |
| 17 | 18.314 | 4 | 1.58313 / 59.4 | element 10, asphere |
| 18 | -108.197 | 1.5 | air |  |
| 19 | infinity | 1.5 | air | stop |
| 20 | 20.155 | 0.9 | 1.84666 / 23.8 | element 11 |
| 21 | 11.906 | 4.89 | 1.48749 / 70.2 | element 12 |
| 22 | -55.753 | d22 | air |  |
| 23 | 95.754 | 0.7 | 1.883 / 40.8 | element 13 |
| 24 | 12.537 | 2.13 | 1.80518 / 25.4 | element 14 |
| 25 | 26.077 | d25 | air |  |
| 26 | 20.826 | 2.9 | 1.57099 / 50.8 | element 15 |
| 27 | -83.36 | 1.42 | air |  |
| 28 | -18.585 | 3.42 | 1.68893 / 31.1 | element 16 |
| 29 | -12.126 | 0.73 | air |  |
| 30 | -10.882 | 1.4 | 1.85135 / 40.1 | element 17, asphere |
| 31 | -41.506 | d31 | air |  |
| 32 | infinity | 1.21 | 1.51633 / 64.1 |  |
| 33 | infinity | 1.1 | air |  |
| 34 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 35 | infinity | d35 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 17 | 0 | -3.03167E-05 | -1.86815E-08 | -3.15213E-11 | 0 |
| 30 | 0 | 1.14172E-05 | -5.62724E-09 | 5.10164E-09 | -2.89528E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.48 | mm | 0.0659 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.5 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 39.65 deg, position 1 | 13.66 | mm | 0.273 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 51.87 | mm | 0.207 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.5 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 14.75 deg, position 2 | 13.66 | mm | 0.273 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 117.7 | mm | 0.471 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.5 | mm | 0.0588 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 6.62 deg, position 3 | 13.66 | mm | 0.273 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_1` (calculated 12.1932): the printed height is that without distortion.
