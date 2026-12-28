# Zoom lens, 10 elements, 28.84 to 67.9 mm, f/2.91

- lens: US11835698B2/example-4
- source: US11835698B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.84 to 67.9
- f_number: 2.91
- half_field_deg: 32.68 to 17.67
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus having
the same". It has 10 elements and 2 aspheric surfaces. The focal length is 28.84 to 67.9 mm at
f/2.91, with a half field of 32.68 to 17.67 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d6 | d15 | d17 | d19 |
|---|---|---|---|---|---|---|---|---|
| 1 | 28.84 | 2.91 | 32.68 | 39.54 | 7.16 | 1.18 | 7.19 | 9.97 |
| 2 | 37.16 | 2.91 | 29 | 24.18 | 7.52 | 1.48 | 7.99 | 13.25 |
| 3 | 67.9 | 2.91 | 17.67 | 0.87 | 6.8 | 1.15 | 11.56 | 25.53 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -143.018 | 1.75 | 1.7725 / 49.6 | element 1 |
| 2 | 32.312 | 2.16 | air |  |
| 3 | 35.717 | 4.55 | 1.84666 / 23.8 | element 2 |
| 4 | 60.204 | d4 | air |  |
| 5 | 48.911 | 4.77 | 1.54072 / 47.2 | element 3 |
| 6 | -68.431 | d6 | air |  |
| 7 | 30.129 | 8.11 | 1.59522 / 67.7 | element 4 |
| 8 | -35.015 | 1.15 | 2.001 / 29.1 | element 5 |
| 9 | 219.719 | 5.51 | air |  |
| 10 | infinity | 4.78 | air | stop |
| 11 | -101.38 | 1.15 | 1.58267 / 46.4 | element 6 |
| 12 | 16.75 | 9.31 | 1.497 / 81.5 | element 7 |
| 13 | -44.21 | 5.92 | air |  |
| 14 | 35.21 | 4.38 | 1.85026 / 32.3 | element 8 |
| 15 | -59.704 | d15 | air |  |
| 16 | -515.642 | 0.75 | 1.7725 / 49.6 | element 9 |
| 17 | 61.351 | d17 | air |  |
| 18 | -18.97 | 1.7 | 1.90525 / 35 | element 10, asphere |
| 19 | -107.214 | d19 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 18 | 0 | -5.66177E-05 | 1.43126E-06 | -1.27451E-08 | 6.21456E-11 | -1.22837E-13 |
| 19 | 0 | -4.8952E-05 | 1.04997E-06 | -8.6128E-09 | 3.71921E-11 | -6.60608E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.84 | mm | 0.115 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 9.97 | mm | 0.0399 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 32.68 deg, position 1 | 18.5 | mm | 0.37 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 37.16 | mm | 0.149 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 13.25 | mm | 0.053 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 29.0 deg, position 2 | 20.6 | mm | 0.412 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 67.9 | mm | 0.272 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 25.53 | mm | 0.102 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 17.67 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 16.6189), `ih_2` (calculated 19.5644): the printed height
  is that without distortion.
