# Zoom lens, 17 elements, 55 to 245 mm, f/4.5 to 6.45

- lens: US9274325B2/example-9
- source: US9274325B2
- example: Numerical Example 9, TABLE-US-00009 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 55 to 245
- f_number: 4.5 to 6.45
- half_field_deg: 13.95 to 3.19
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup device provided
with the same". It has 17 elements and 3 aspheric surfaces. The focal length is 55 to 245 mm at
f/4.5 to 6.45, with a half field of 13.95 to 3.19 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d10 | d23 | d26 | d29 |
|---|---|---|---|---|---|---|---|---|
| 1 | 55 | 4.5 | 13.95 | 1.17 | 16.6 | 3.96 | 16.03 | 18 |
| 2 | 134 | 5.29 | 5.82 | 41.84 | 4.99 | 7.23 | 17.73 | 21.16 |
| 3 | 245 | 6.45 | 3.19 | 55.87 | 0.88 | 2.1 | 22.53 | 39.41 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 68.432 | 3.06 | 1.497 / 81.5 | element 1 |
| 2 | 168.04 | 0.2 | air |  |
| 3 | 78.052 | 1.5 | 1.83481 / 42.7 | element 2 |
| 4 | 43.199 | 6.58 | 1.497 / 81.5 | element 3 |
| 5 | -361.938 | d5 | air |  |
| 6 | -193.489 | 0.9 | 1.804 / 46.6 | element 4 |
| 7 | 19.964 | 2.7 | 1.92286 / 18.9 | element 5 |
| 8 | 40.752 | 2.26 | air |  |
| 9 | -30.12 | 0.9 | 1.883 / 40.8 | element 6 |
| 10 | -129.085 | d10 | air |  |
| 11 | 26.148 | 2.81 | 1.73077 / 40.5 | element 7, asphere |
| 12 | -1721.11 | 7.13 | air |  |
| 13 | 16.672 | 5 | 1.497 / 81.5 | element 8 |
| 14 | -40.477 | 0.9 | 1.84666 / 23.9 | element 9 |
| 15 | 34.745 | 2.9 | air |  |
| 16 | infinity | 3.1 | air | stop |
| 17 | 61.848 | 1.62 | 1.58313 / 59.4 | element 10, asphere |
| 18 | -90.7 | 3.5 | air | asphere |
| 19 | -57.844 | 1.81 | 1.8061 / 33.3 | element 11 |
| 20 | -17.841 | 0.6 | 1.6935 / 53.2 | element 12 |
| 21 | 34.829 | 5.14 | air |  |
| 22 | 25.894 | 2.65 | 1.48749 / 70.2 | element 13 |
| 23 | -24.704 | d23 | air |  |
| 24 | 195.568 | 0.6 | 1.59522 / 67.7 | element 14 |
| 25 | 16.216 | 1.13 | 1.8 / 29.8 | element 15 |
| 26 | 18.168 | d26 | air |  |
| 27 | -39.688 | 3.08 | 1.70154 / 41.2 | element 16 |
| 28 | -14.057 | 1 | 1.59522 / 67.7 | element 17 |
| 29 | -69.193 | d29 | air |  |
| 30 | infinity | 1.7 | 1.51633 / 64.1 |  |
| 31 | infinity | 1.45 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 11 | 0 | 2.04336E-06 | 4.24691E-09 | 4.27758E-12 | 0 | 0 |
| 17 | 0 | -7.77587E-05 | 3.76104E-07 | 6.7524E-09 | 3.55612E-11 | -4.05035E-13 |
| 18 | 0 | -4.21165E-07 | 5.40618E-07 | 8.15067E-09 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 55 | mm | 0.22 | printed | TABLE-US-00009 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 20.57 | mm | 0.0823 | printed | TABLE-US-00009 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 13.95 deg, position 1 | 13.66 | mm | 0.273 | printed | TABLE-US-00009 or the text next to it |
| f_2 | focal length | position 2 | 134 | mm | 0.536 | printed | TABLE-US-00009 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 23.72 | mm | 0.0949 | printed | TABLE-US-00009 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 5.82 deg, position 2 | 13.66 | mm | 0.273 | printed | TABLE-US-00009 or the text next to it |
| f_3 | focal length | position 3 | 245 | mm | 0.98 | printed | TABLE-US-00009 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 41.97 | mm | 0.168 | printed | TABLE-US-00009 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 3.19 deg, position 3 | 13.66 | mm | 0.273 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, aspheric terms.
- **Doubtful value** `ih_2` (calculated 13.9911): printed image height 13.66; the real chief ray at
  the printed half angle 5.82 reaches 13.99 (distortion, rounded sensor size).
