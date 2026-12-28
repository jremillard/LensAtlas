# Zoom lens, 13 elements, 18.58 to 53.36 mm, f/3.6 to 5.69

- lens: US8908284B2/embodiment-1
- source: US8908284B2
- example: Numerical Embodiment 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.58 to 53.36
- f_number: 3.6 to 5.69
- half_field_deg: 36.33 to 14.36
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and optical apparatus equipped with
zoom lens". It has 13 elements and 4 aspheric surfaces. The focal length is 18.58 to 53.36 mm at
f/3.6 to 5.69, with a half field of 36.33 to 14.36 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d9 | d11 | d13 | d25 | d29 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 18.58 | 3.6 | 36.33 | 0.6 | 12.88 | 3.21 | 2.48 | 11.38 | 0.495386 |
| 2 | 27.82 | 4.27 | 26.15 | 8.07 | 7.33 | 3.97 | 1.71 | 17.48 | 0.496656 |
| 3 | 53.36 | 5.69 | 14.36 | 20.2 | 0.54 | 4.67 | 1.02 | 30.69 | 0.490186 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 46.669 | 1.7 | 1.84666 / 23.9 | element 1 |
| 2 | 35.524 | 4.6 | 1.6968 / 55.5 | element 2 |
| 3 | 204.82 | d3 | air |  |
| 4 | 34.378 | 1.2 | 1.83481 / 42.7 | element 3 |
| 5 | 10.658 | 6.37 | air |  |
| 6 | -54.819 | 1 | 1.85135 / 40.1 | element 4, asphere |
| 7 | 40.459 | 0.15 | air |  |
| 8 | 21.274 | 2.6 | 1.92286 / 18.9 | element 5 |
| 9 | 74.846 | d9 | air |  |
| 10 | 16.794 | 1.4 | 1.7725 / 49.6 | element 6 |
| 11 | 36.819 | d11 | air |  |
| 12 | -16.363 | 0.55 | 1.883 / 40.8 | element 7 |
| 13 | -55.623 | d13 | air |  |
| 14 | 14.081 | 3.8 | 1.6968 / 55.5 | element 8 |
| 15 | -14.081 | 0.8 | 1.84666 / 23.9 | element 9 |
| 16 | -24.638 | 0.8 | air |  |
| 17 | infinity | 2 | air | stop |
| 18 | 23.987 | 2 | 1.58313 / 59.4 | element 10, asphere |
| 19 | 82.591 | 2.8 | air | asphere |
| 20 | -42.91 | 0.6 | 1.90366 / 31.3 | element 11 |
| 21 | 26.991 | 6 | air |  |
| 22 | 25.069 | 2 | 1.52996 / 55.8 | element 12 |
| 23 | 25.588 | 1.99 | air | asphere |
| 24 | -201.896 | 2 | 1.84666 / 23.9 | element 13 |
| 25 | -43.203 | d25 | air |  |
| 26 | infinity | 1.21 | 1.51633 / 64.1 |  |
| 27 | infinity | 1.1 | air |  |
| 28 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 29 | infinity | d29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 20.3284 | 1.34534E-05 | 9.74836E-08 | -5.46269E-10 | 7.4862E-12 | 0 |
| 18 | -4.0286 | -1.06804E-04 | -4.99512E-06 | -1.13675E-08 | -3.18466E-09 | 6.43346E-11 |
| 19 | 0 | 1.4082E-04 | -3.17915E-06 | -8.57069E-08 | 1.14883E-09 | -1.17453E-12 |
| 23 | -0.967257 | -2.37994E-05 | 1.12104E-07 | 5.00265E-11 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.58 | mm | 0.0743 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.5 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 36.33 deg, position 1 | 13.66 | mm | 0.273 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 27.82 | mm | 0.111 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.5 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 26.15 deg, position 2 | 13.66 | mm | 0.273 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 53.36 | mm | 0.213 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.5 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 14.36 deg, position 3 | 13.66 | mm | 0.273 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_1` (calculated 12.9968): the printed height is that without distortion.
