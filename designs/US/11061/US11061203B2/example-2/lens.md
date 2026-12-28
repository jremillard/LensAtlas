# Zoom lens, 12 elements, 12.21 to 47.63 mm, f/1.75 to 4

- lens: US11061203B2/example-2
- source: US11061203B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.21 to 47.63
- f_number: 1.75 to 4
- half_field_deg: 41.36 to 12.72
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens, and image pickup apparatus and
image pickup system including the zoom lens". It has 12 elements and 2 aspheric surfaces. The focal
length is 12.21 to 47.63 mm at f/1.75 to 4, with a half field of 41.36 to 12.72 degrees. The table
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
| 1 | 12.21 | 1.75 | 41.36 | 49 | 2.94 | 2.73 | 9.09 |
| 2 | 24.27 | 2.87 | 23.89 | 26 | 12.51 | 22.61 | 2.64 |
| 3 | 47.63 | 4 | 12.72 | 3 | 42.45 | 13.72 | 4.59 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 200.063 | 2 | 1.83481 / 42.7 | element 1 |
| 2 | 21.268 | 13.17 | air |  |
| 3 | -40.215 | 1.5 | 1.48749 / 70.2 | element 2 |
| 4 | 682.578 | 2.46 | air |  |
| 5 | 69.659 | 2.54 | 1.89286 / 20.4 | element 3 |
| 6 | 387.657 | d6 | air |  |
| 7 | infinity | 0.71 | air | stop |
| 8 | 35.502 | 5.79 | 1.58313 / 59.4 | element 4, asphere |
| 9 | -57.306 | 1 | air | asphere |
| 10 | 16.439 | 5.07 | 1.48749 / 70.2 | element 5 |
| 11 | 45.314 | 1 | 1.56732 / 42.8 | element 6 |
| 12 | 14.436 | 3.82 | air |  |
| 13 | 83.34 | 1 | 1.90366 / 31.3 | element 7 |
| 14 | 23.068 | 5.64 | 1.497 / 81.5 | element 8 |
| 15 | -31.39 | d15 | air |  |
| 16 | -46.384 | 1 | 1.497 / 81.5 | element 9 |
| 17 | 75.034 | d17 | air |  |
| 18 | 21.655 | 4.54 | 1.83481 / 42.7 | element 10 |
| 19 | 66.936 | 1.2 | 1.68893 / 31.1 | element 11 |
| 20 | 17.04 | 2.35 | air |  |
| 21 | 27.225 | 5.84 | 1.497 / 81.5 | element 12 |
| 22 | -64.216 | d22 | air |  |
| 23 | infinity | 1.2 | 1.51633 / 64.1 |  |
| 24 | infinity | 5.35 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 8 | 0 | -7.26616E-06 | 8.82597E-09 | -3.76146E-11 | 0 | 0 |
| 9 | 0 | 3.29007E-06 | 1.07738E-08 | -4.05256E-11 | -9.6282E-14 | 4.28769E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.21 | mm | 0.0488 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 15.23 | mm | 0.0609 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.36 deg, position 1 | 10.75 | mm | 0.215 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 24.27 | mm | 0.0971 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 8.78 | mm | 0.0351 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 23.89 deg, position 2 | 10.75 | mm | 0.215 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 47.63 | mm | 0.191 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 10.73 | mm | 0.0429 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 12.72 deg, position 3 | 10.75 | mm | 0.215 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 8.32508), `ih_2` (calculated 9.99955): the printed height
  is that without distortion.
