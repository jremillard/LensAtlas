# Zoom lens, 6 elements, 18.53 to 43.6 mm, f/4.56 to 6.5

- lens: US11662560B2/example-4
- source: US11662560B2
- example: Numerical Example 4, TABLE-US-00014 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.53 to 43.6
- f_number: 4.56 to 6.5
- half_field_deg: 33.79 to 17.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus". It has
6 elements and 3 aspheric surfaces. The focal length is 18.53 to 43.6 mm at f/4.56 to 6.5, with a
half field of 33.79 to 17.4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d9 | d11 | d13 |
|---|---|---|---|---|---|---|---|
| 1 | 18.53 | 4.56 | 33.79 | 32.64 | 2.37 | 7.98 | 29.73 |
| 2 | 26 | 5.17 | 27.72 | 18 | 2.28 | 8.08 | 36.16 |
| 3 | 43.6 | 6.5 | 17.4 | 2.64 | 2.75 | 7.61 | 48.88 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.893 | 1 | 1.63854 / 55.4 | element 1 |
| 2 | 14.386 | 7.03 | air |  |
| 3 | -85.298 | 1.7 | 1.5311 / 55.9 | element 2 |
| 4 | 97.643 | 0.4 | air | asphere |
| 5 | 23.337 | 2.24 | 1.84666 / 23.8 | element 3 |
| 6 | 34.716 | d6 | air |  |
| 7 | infinity | 1 | air | stop |
| 8 | 16.308 | 2.56 | 1.7725 / 49.6 | element 4, asphere |
| 9 | -58.463 | d9 | air |  |
| 10 | 42172.073 | 0.6 | 1.8081 / 22.8 | element 5 |
| 11 | 19.038 | d11 | air |  |
| 12 | -263.369 | 2.08 | 1.5311 / 55.9 | element 6, asphere |
| 13 | -27.99 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | -4.47785E-06 | 4.80655E-08 | -5.32262E-10 | 1.27701E-12 |
| 8 | 0 | -3.43112E-05 | 3.14927E-08 | -2.95172E-09 | 4.26192E-11 |
| 12 | 0 | -3.22505E-05 | 1.56251E-07 | -1.96015E-08 | 3.12929E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.53 | mm | 0.0741 | printed | TABLE-US-00014 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 29.73 | mm | 0.119 | printed | TABLE-US-00014 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 33.79 deg, position 1 | 12.4 | mm | 0.248 | printed | TABLE-US-00014 or the text next to it |
| f_2 | focal length | position 2 | 26 | mm | 0.104 | printed | TABLE-US-00014 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 36.16 | mm | 0.145 | printed | TABLE-US-00014 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 27.72 deg, position 2 | 13.66 | mm | 0.273 | printed | TABLE-US-00014 or the text next to it |
| f_3 | focal length | position 3 | 43.6 | mm | 0.174 | printed | TABLE-US-00014 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 48.88 | mm | 0.196 | printed | TABLE-US-00014 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 17.4 deg, position 3 | 13.66 | mm | 0.273 | printed | TABLE-US-00014 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 11.0931), `ih_2` (calculated 12.9264): the printed height
  is that without distortion.
