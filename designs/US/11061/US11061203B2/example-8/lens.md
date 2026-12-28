# Zoom lens, 11 elements, 12 to 39.6 mm, f/1.75 to 4.1

- lens: US11061203B2/example-8
- source: US11061203B2
- example: Numerical Example 8, TABLE-US-00008 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12 to 39.6
- f_number: 1.75 to 4.1
- half_field_deg: 41.86 to 15.19
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens, and image pickup apparatus and
image pickup system including the zoom lens". It has 11 elements and 2 aspheric surfaces. The focal
length is 12 to 39.6 mm at f/1.75 to 4.1, with a half field of 41.86 to 15.19 degrees. The table
gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d15 | d17 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 12 | 1.75 | 41.86 | 48.96 | 2.6 | 1.58 | 12.13 |
| 2 | 24.12 | 2.8 | 24.02 | 27.06 | 8.48 | 26.01 | 3.72 |
| 3 | 39.6 | 4.1 | 15.19 | 5.16 | 16.49 | 25.52 | 18.11 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 215.778 | 2 | 1.83481 / 42.7 | element 1 |
| 2 | 21.39 | 11.45 | air |  |
| 3 | -48.017 | 1.5 | 1.48749 / 70.2 | element 2 |
| 4 | 85.153 | 2 | air |  |
| 5 | 52.905 | 2.86 | 1.89286 / 20.4 | element 3 |
| 6 | 176.248 | d6 | air |  |
| 7 | infinity | 1.57 | air | stop |
| 8 | 71.848 | 5.41 | 1.58313 / 59.4 | element 4, asphere |
| 9 | -47.799 | 2.21 | air | asphere |
| 10 | 20.696 | 7.52 | 1.497 / 81.5 | element 5 |
| 11 | -73.506 | 1.4 | air |  |
| 12 | 49.609 | 0.9 | 1.90366 / 31.3 | element 6 |
| 13 | 15.856 | 2.3 | air |  |
| 14 | 35.756 | 3.12 | 1.497 / 81.5 | element 7 |
| 15 | -49.242 | d15 | air |  |
| 16 | -50.319 | 0.8 | 1.497 / 81.5 | element 8 |
| 17 | 27.093 | d17 | air |  |
| 18 | 27.112 | 4.26 | 1.83481 / 42.7 | element 9 |
| 19 | 188.985 | 1.2 | 1.68893 / 31.1 | element 10 |
| 20 | 21.977 | 2.16 | air |  |
| 21 | 32.586 | 4.93 | 1.497 / 81.5 | element 11 |
| 22 | -53.147 | d22 | air |  |
| 23 | infinity | 1.2 | 1.51633 / 64.1 |  |
| 24 | infinity | 4.35 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 8 | 0 | -3.51294E-05 | -7.19525E-08 | -2.78685E-11 | -2.8056E-12 | 1.62205E-14 |
| 9 | 0 | -1.96741E-05 | -5.25613E-08 | 1.31302E-11 | -1.85017E-12 | 1.00084E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12 | mm | 0.051 | printed | TABLE-US-00008 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 17.27 | mm | 0.0691 | printed | TABLE-US-00008 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.86 deg, position 1 | 10.75 | mm | 0.215 | printed | TABLE-US-00008 or the text next to it |
| f_2 | focal length | position 2 | 24.12 | mm | 0.0965 | printed | TABLE-US-00008 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 8.86 | mm | 0.0354 | printed | TABLE-US-00008 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 24.02 deg, position 2 | 10.75 | mm | 0.215 | printed | TABLE-US-00008 or the text next to it |
| f_3 | focal length | position 3 | 39.6 | mm | 0.158 | printed | TABLE-US-00008 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 23.25 | mm | 0.093 | printed | TABLE-US-00008 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 15.19 deg, position 3 | 10.75 | mm | 0.215 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 8.40255), `ih_2` (calculated 10.0461), `ih_3` (calculated
  10.3488): the printed height is that without distortion.
