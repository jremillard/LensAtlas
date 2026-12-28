# Zoom lens, 10 elements, 3.09 to 17.97 mm, f/1.78 to 1.85

- lens: US9958654B2/data-7
- source: US9958654B2
- example: Numerical Data 7, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.09 to 17.97
- f_number: 1.78 to 1.85
- half_field_deg: 27.02 to 5.01
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 10 elements and 3 aspheric surfaces. The focal length is 3.09 to 17.97
mm at f/1.78 to 1.85, with a half field of 27.02 to 5.01 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d11 | d16 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 3.09 | 1.78 | 27.02 | 0.65 | 7.98 | 2.71 | 2.6 |
| 2 | 8.32 | 1.85 | 10.71 | 5.31 | 3.32 | 1.73 | 3.58 |
| 3 | 17.97 | 1.85 | 5.01 | 7.93 | 0.7 | 2.5 | 2.81 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 40.618 | 0.6 | 1.95906 / 17.5 | element 1 |
| 2 | 19.207 | 2.56 | 1.7725 / 49.6 | element 2 |
| 3 | -64.962 | 0.15 | air |  |
| 4 | 9.419 | 1.76 | 1.7725 / 49.6 | element 3 |
| 5 | 15.871 | d5 | air |  |
| 6 | 22.381 | 0.35 | 1.91082 / 35.3 | element 4 |
| 7 | 4.385 | 1.87 | air |  |
| 8 | -6.713 | 0.3 | 1.7725 / 49.6 | element 5 |
| 9 | 7.619 | 0.58 | air |  |
| 10 | 10.22 | 0.93 | 1.95906 / 17.5 | element 6 |
| 11 | -78.242 | d11 | air |  |
| 12 | infinity | 0 | air | stop |
| 13 | 4.247 | 1.96 | 1.76802 / 49.2 | element 7, asphere |
| 14 | -12.738 | 0.15 | air | asphere |
| 15 | 17.148 | 0.35 | 1.85478 / 24.8 | element 8 |
| 16 | 4.072 | d16 | air |  |
| 17 | 8.435 | 1.97 | 1.76802 / 49.2 | element 9, asphere |
| 18 | -5.401 | 0.3 | 1.95906 / 17.5 | element 10 |
| 19 | -11.557 | d19 | air |  |
| 20 | infinity | 0.8 | 1.51 / 60 |  |
| 21 | infinity | 1.1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | 0 | -1.33532E-03 | -8.94428E-05 | 1.33608E-05 | -1.41087E-06 |
| 14 | 0 | 1.69663E-03 | -6.03799E-05 | 0 | 0 |
| 17 | 0 | -5.66209E-04 | 4.67397E-05 | -2.10539E-05 | 1.15405E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.09 | mm | 0.0124 | printed | TABLE-US-00007 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 4.23 | mm | 0.0169 | printed | TABLE-US-00007 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 27.02 deg, position 1 | 1.58 | mm | 0.0316 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 8.32 | mm | 0.0333 | printed | TABLE-US-00007 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 5.21 | mm | 0.0208 | printed | TABLE-US-00007 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 10.71 deg, position 2 | 1.58 | mm | 0.0316 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 17.97 | mm | 0.0719 | printed | TABLE-US-00007 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 4.44 | mm | 0.0178 | printed | TABLE-US-00007 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 5.01 deg, position 3 | 1.58 | mm | 0.0316 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih_1` (calculated 1.49684): the printed height is that without distortion.
