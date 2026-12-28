# Zoom lens, 10 elements, 2.65 to 6.12 mm, f/1.24 to 1.9

- lens: US9575296B2/example-3
- source: US9575296B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 2.65 to 6.12
- f_number: 1.24 to 1.9
- half_field_deg: 48.53 to 26.11
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup device including
the same". It has 10 elements and 2 aspheric surfaces. The focal length is 2.65 to 6.12 mm at f/1.24
to 1.9, with a half field of 48.53 to 26.11 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d7 | d8 | d18 |
|---|---|---|---|---|---|---|
| 1 | 2.65 | 1.24 | 48.53 | 13.26 | 4.67 | 2.73 |
| 2 | 4.04 | 1.46 | 36.6 | 6.5 | 2.86 | 4.54 |
| 3 | 6.12 | 1.9 | 26.11 | 3.65 | 0.15 | 7.26 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.593 | 1 | 2.001 / 29.1 | element 1 |
| 2 | 7.052 | 7.65 | air |  |
| 3 | -19.072 | 0.75 | 1.6516 / 58.5 | element 2 |
| 4 | 26.591 | 0.57 | air |  |
| 5 | 30.135 | 0.7 | 1.60311 / 60.6 | element 3 |
| 6 | 14.131 | 1.99 | 1.94595 / 18 | element 4 |
| 7 | 60.753 | d7 | air |  |
| 8 | infinity | d8 | air | stop |
| 9 | 11.625 | 2.8 | 1.55332 / 71.7 | element 5, asphere |
| 10 | -36.871 | 0.15 | air | asphere |
| 11 | 14.886 | 4.5 | 1.43875 / 94.9 | element 6 |
| 12 | -9.332 | 0.15 | air |  |
| 13 | 14.679 | 0.6 | 1.90366 / 31.3 | element 7 |
| 14 | 5.065 | 1.68 | 1.60311 / 60.6 | element 8 |
| 15 | 6.777 | 1.35 | air |  |
| 16 | 9.963 | 2.73 | 1.83481 / 42.7 | element 9 |
| 17 | -6.576 | 0.75 | 1.7552 / 27.5 | element 10 |
| 18 | 19.244 | d18 | air |  |
| 19 | infinity | 2 | 1.52 / 61.4 |  |
| 20 | infinity | 0.45 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 9 | 0.998229 | -2.24918E-04 | 1.13961E-06 | 1.08949E-07 | -8.62967E-09 | 1.56632E-23 |
| 10 | -77.2107 | 2.3668E-04 | 1.04466E-05 | 4.78774E-08 | -6.14514E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.65 | mm | 0.0106 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 4.5 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 48.53 deg, position 1 | 3 | mm | 0.06 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 4.04 | mm | 0.0162 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 6.31 | mm | 0.0252 | printed | TABLE-US-00003 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 36.6 deg, position 2 | 3 | mm | 0.06 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 6.12 | mm | 0.0245 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 9.02 | mm | 0.0361 | printed | TABLE-US-00003 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 26.11 deg, position 3 | 3 | mm | 0.06 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 2.14538), `ih_2` (calculated 2.53908), `ih_3` (calculated
  2.78679): the printed height is that without distortion.
