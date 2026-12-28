# Zoom lens, 9 elements, 2.59 to 5.94 mm, f/1.25 to 1.82

- lens: US9575296B2/example-4
- source: US9575296B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 2.59 to 5.94
- f_number: 1.25 to 1.82
- half_field_deg: 49.61 to 27.09
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup device including
the same". It has 9 elements and 3 aspheric surfaces. The focal length is 2.59 to 5.94 mm at f/1.25
to 1.82, with a half field of 49.61 to 27.09 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d8 | d17 |
|---|---|---|---|---|---|---|
| 1 | 2.59 | 1.25 | 49.61 | 16.27 | 4.94 | 3.88 |
| 2 | 3.93 | 1.46 | 37.73 | 8.26 | 3.18 | 5.64 |
| 3 | 5.94 | 1.82 | 27.09 | 4.51 | 0.55 | 8.27 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.341 | 1.05 | 2.001 / 29.1 | element 1 |
| 2 | 7.35 | 7.01 | air |  |
| 3 | -24.345 | 0.7 | 1.7725 / 49.6 | element 2 |
| 4 | 23.447 | 0.71 | air |  |
| 5 | 24.178 | 0.65 | 1.7725 / 49.6 | element 3 |
| 6 | 13.991 | 2.24 | 1.94595 / 18 | element 4 |
| 7 | 123.813 | d7 | air |  |
| 8 | infinity | d8 | air | stop |
| 9 | 10.671 | 2.86 | 1.55332 / 71.7 | element 5, asphere |
| 10 | -34.862 | 0.15 | air | asphere |
| 11 | 15.038 | 4.26 | 1.43875 / 94.9 | element 6 |
| 12 | -10.644 | 0.15 | air |  |
| 13 | 21.294 | 0.55 | 1.80518 / 25.4 | element 7 |
| 14 | 6.546 | 1.18 | air |  |
| 15 | 12.081 | 3.48 | 1.76802 / 49.2 | element 8, asphere |
| 16 | -6.369 | 0.6 | 1.64769 / 33.8 | element 9 |
| 17 | 27.848 | d17 | air |  |
| 18 | infinity | 2 | 1.52 / 61.4 |  |
| 19 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | 0.82666 | -2.67156E-04 | -2.86003E-06 | 1.26883E-07 | -5.69068E-09 |
| 10 | -67.0555 | 1.33759E-04 | 5.71826E-06 | 2.57656E-08 | -3.10014E-09 |
| 15 | 0 | -7.4933E-05 | 2.8689E-08 | -2.73099E-07 | 1.14677E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.59 | mm | 0.0104 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 5.7 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 49.61 deg, position 1 | 3.04 | mm | 0.0608 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 3.93 | mm | 0.0157 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 7.45 | mm | 0.0298 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 37.73 deg, position 2 | 3.04 | mm | 0.0608 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 5.94 | mm | 0.0238 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 10.08 | mm | 0.0403 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 27.09 deg, position 3 | 3.04 | mm | 0.0608 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 2.13954), `ih_2` (calculated 2.54445), `ih_3` (calculated
  2.80461): the printed height is that without distortion.
