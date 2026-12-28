# Zoom lens, 9 elements, 2.64 to 6.13 mm, f/1.24 to 1.79

- lens: US9575296B2/example-2
- source: US9575296B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 2.64 to 6.13
- f_number: 1.24 to 1.79
- half_field_deg: 48.65 to 26.08
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup device including
the same". It has 9 elements and 3 aspheric surfaces. The focal length is 2.64 to 6.13 mm at f/1.24
to 1.79, with a half field of 48.65 to 26.08 degrees. The table gives 3 positions.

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
| 1 | 2.64 | 1.24 | 48.65 | 17.45 | 3.77 | 2.93 |
| 2 | 4.04 | 1.44 | 36.62 | 8.31 | 2.32 | 4.37 |
| 3 | 6.13 | 1.79 | 26.08 | 3.65 | 0.15 | 6.55 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.997 | 1 | 2.001 / 29.1 | element 1 |
| 2 | 7.524 | 6.23 | air |  |
| 3 | -21.024 | 0.7 | 1.6968 / 55.5 | element 2 |
| 4 | 35.907 | 1.23 | air |  |
| 5 | 33.508 | 0.7 | 1.83481 / 42.7 | element 3 |
| 6 | 19.3 | 2.7 | 1.94595 / 18 | element 4 |
| 7 | -577.343 | d7 | air |  |
| 8 | infinity | d8 | air | stop |
| 9 | 9.887 | 2.82 | 1.55332 / 71.7 | element 5, asphere |
| 10 | -57.903 | 0.15 | air | asphere |
| 11 | 12.063 | 4.3 | 1.43387 / 95.1 | element 6 |
| 12 | -9.369 | 0.15 | air |  |
| 13 | 42.105 | 0.6 | 1.80518 / 25.4 | element 7 |
| 14 | 7.286 | 0.85 | air |  |
| 15 | 9.899 | 3.2 | 1.85135 / 40.1 | element 8, asphere |
| 16 | -6.282 | 0.7 | 1.71736 / 29.5 | element 9 |
| 17 | 11.959 | d17 | air |  |
| 18 | infinity | 2 | 1.52 / 61.4 |  |
| 19 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | 0.82666 | -3.71954E-04 | -5.91269E-06 | 2.16802E-07 | -1.31069E-08 |
| 10 | -67.0555 | 1.07505E-04 | 4.77452E-06 | -2.35776E-08 | -2.80096E-09 |
| 15 | 0 | -4.49192E-04 | -1.19662E-05 | 5.93493E-09 | -1.15904E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.64 | mm | 0.0106 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 4.74 | mm | 0.019 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 48.65 deg, position 1 | 3 | mm | 0.06 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 4.04 | mm | 0.0162 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 6.19 | mm | 0.0248 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 36.62 deg, position 2 | 3 | mm | 0.06 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 6.13 | mm | 0.0245 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 8.36 | mm | 0.0334 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 26.08 deg, position 3 | 3 | mm | 0.06 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 2.15005), `ih_2` (calculated 2.56065), `ih_3` (calculated
  2.81191): the printed height is that without distortion.
