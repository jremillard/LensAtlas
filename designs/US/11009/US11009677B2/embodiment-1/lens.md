# Zoom lens, 12 elements, 5.34 to 114.77 mm, f/1.65 to 3.71

- lens: US11009677B2/embodiment-1
- source: US11009677B2
- example: Numerical Embodiment 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.34 to 114.77
- f_number: 1.65 to 3.71
- half_field_deg: 36.86 to 2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens, image pickup apparatus including
zoom lens, and image pickup system". It has 12 elements and 3 aspheric surfaces. The focal length is
5.34 to 114.77 mm at f/1.65 to 3.71, with a half field of 36.86 to 2 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d13 | d14 | d20 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.34 | 1.65 | 36.86 | 0.6 | 31.04 | 9.92 | 3.58 | 2.38 |
| 2 | 43.72 | 3.3 | 5.23 | 24.8 | 6.85 | 2.4 | 7.03 | 6.45 |
| 3 | 114.77 | 3.71 | 2 | 30.84 | 0.8 | 0.6 | 2.27 | 13.01 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 59.142 | 1.5 | 1.85478 / 24.8 | element 1 |
| 2 | 30.477 | 6.95 | 1.497 / 81.5 | element 2 |
| 3 | 719.759 | 0.15 | air |  |
| 4 | 32.916 | 3.84 | 1.83481 / 42.7 | element 3 |
| 5 | 131.359 | d5 | air |  |
| 6 | 93.715 | 0.9 | 1.91082 / 35.3 | element 4 |
| 7 | 9.746 | 3.99 | air |  |
| 8 | 43.827 | 0.7 | 1.83481 / 42.7 | element 5 |
| 9 | 21.449 | 2.51 | air |  |
| 10 | -32.227 | 0.65 | 1.7725 / 49.6 | element 6 |
| 11 | 38.138 | 0.15 | air |  |
| 12 | 22.476 | 2.28 | 1.95906 / 17.5 | element 7 |
| 13 | -370.085 | d13 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | 10.918 | 4.15 | 1.6935 / 53.2 | element 8, asphere |
| 16 | 203.15 | 4.43 | air |  |
| 17 | 8.385 | 0.6 | 1.95906 / 17.5 | element 9 |
| 18 | 5.568 | 3.61 | air |  |
| 19 | 12.503 | 3.4 | 1.4971 / 81.6 | element 10, asphere |
| 20 | -15.263 | d20 | air | asphere |
| 21 | -34.076 | 0.5 | 1.95375 / 32.3 | element 11 |
| 22 | 16.649 | d22 | air |  |
| 23 | 22.825 | 1.99 | 2.001 / 29.1 | element 12 |
| 24 | -37.175 | 2.58 | air |  |
| 25 | infinity | 1.72 | 1.51633 / 64.1 |  |
| 26 | infinity | 2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 15 | -1.83932 | 1.13163E-04 | -4.26087E-07 | 4.40683E-09 | -3.84758E-11 |
| 19 | 1.35935 | -3.16271E-04 | -2.23477E-06 | -2.2502E-07 | 0 |
| 20 | 0 | -3.62501E-04 | -4.73602E-06 | -1.09879E-07 | -3.13085E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.34 | mm | 0.0214 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 5.72 | mm | 0.0229 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 36.86 deg, position 1 | 4 | mm | 0.08 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 43.72 | mm | 0.175 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 5.72 | mm | 0.0229 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 5.23 deg, position 2 | 4 | mm | 0.08 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 114.77 | mm | 0.459 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 5.72 | mm | 0.0574 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 2.0 deg, position 3 | 4 | mm | 0.08 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_1` (calculated 3.76231): the printed height is that without distortion.
