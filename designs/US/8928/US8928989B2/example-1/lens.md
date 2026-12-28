# Zoom lens, 13 elements, 4.43 to 41.71 mm, f/3.11 to 6.07

- lens: US8928989B2/example-1
- source: US8928989B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.43 to 41.71
- f_number: 3.11 to 6.07
- half_field_deg: 36.96 to 5.31
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus equipped
with zoom lens". It has 13 elements and 4 aspheric surfaces. The focal length is 4.43 to 41.71 mm at
f/3.11 to 6.07, with a half field of 36.96 to 5.31 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 18.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d15 | d23 | d25 | d27 | d31 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 4.43 | 3.11 | 36.96 | 0.5 | 4.75 | 12.8 | 0.91 | 5.56 | 7.65 | 0.510592 |
| 2 | 16.29 | 4.91 | 13.38 | 10.31 | 0.94 | 5.24 | 8.47 | 10.03 | 3.18 | 0.507309 |
| 3 | 41.71 | 6.07 | 5.31 | 17.16 | 0.93 | 0.32 | 13.39 | 10.79 | 2.43 | 0.511059 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.442 | 1.1 | 1.84666 / 23.9 | element 1 |
| 2 | 18.14 | 4 | 1.48749 / 70.2 | element 2 |
| 3 | 58.222 | 0.1 | air |  |
| 4 | 21.74 | 2.8 | 1.7725 / 49.6 | element 3 |
| 5 | 88.35 | d5 | air |  |
| 6 | 88.743 | 1.05 | 1.84954 / 40.1 | element 4 |
| 7 | 5.649 | 3.78 | air | asphere |
| 8 | -11.341 | 0.6 | 1.883 / 40.8 | element 5 |
| 9 | 24.462 | 0.16 | air |  |
| 10 | 17.486 | 2.35 | 1.92286 / 18.9 | element 6 |
| 11 | -23.1 | d11 | air |  |
| 12 | infinity | 8 | 1.834 / 37.2 |  |
| 13 | infinity | 0.68 | air |  |
| 14 | -24.294 | 0.6 | 1.7725 / 49.6 | element 7 |
| 15 | -41.535 | d15 | air |  |
| 16 | 8.978 | 2 | 1.55332 / 71.7 | element 8, asphere |
| 17 | -32.298 | 1.02 | air | asphere |
| 18 | infinity | 1.02 | air | stop |
| 19 | 11.955 | 0.6 | 1.84666 / 23.9 | element 9 |
| 20 | 7.462 | 1.33 | air |  |
| 21 | 14.272 | 2.7 | 1.48749 / 70.2 | element 10 |
| 22 | -7.881 | 0.61 | 1.883 / 40.8 | element 11 |
| 23 | -12.552 | d23 | air |  |
| 24 | -46.317 | 0.7 | 1.60311 / 60.6 | element 12 |
| 25 | 11.13 | d25 | air |  |
| 26 | 12.732 | 3.35 | 1.48749 / 70.2 | element 13, asphere |
| 27 | -14.944 | d27 | air |  |
| 28 | infinity | 0.3 | 1.51633 / 64.1 |  |
| 29 | infinity | 1.5 | air |  |
| 30 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 31 | infinity | d31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0 | -1.08503E-04 | -6.19351E-06 | 2.36397E-07 | -1.20711E-08 |
| 16 | -0.471075 | -5.10203E-05 | 1.185E-07 | -1.31444E-08 | 0 |
| 17 | -18.7937 | 3.60355E-05 | 0 | 0 | 0 |
| 26 | 0 | -9.54239E-05 | -9.58971E-07 | 8.96786E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.43 | mm | 0.0177 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.5 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 36.96 deg, position 1 | 3.33 | mm | 0.0666 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 16.29 | mm | 0.0652 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.5 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 13.38 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 41.71 | mm | 0.167 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.5 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 5.31 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_1` (calculated 2.93641): the printed height is that without distortion.
