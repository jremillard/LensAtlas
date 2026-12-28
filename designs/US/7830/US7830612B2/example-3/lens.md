# Zoom lens, 15 elements, 5.15 to 99.1 mm, f/2.87 to 5.48

- lens: US7830612B2/example-3
- source: US7830612B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.15 to 99.1
- f_number: 2.87 to 5.48
- half_field_deg: 36.78 to 2.22
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kanushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 15 elements and one aspheric surface. The focal length is 5.15 to 99.1
mm at f/2.87 to 5.48, with a half field of 36.78 to 2.22 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d13 | d14 | d21 | d24 | d27 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 5.15 | 2.87 | 36.78 | 0.9 | 24.11 | 10.39 | 1 | 4.4 | 7.81 |
| 2 | 20.27 | 3.83 | 10.75 | 24.02 | 5.11 | 3.54 | 3.39 | 5.98 | 15.48 |
| 3 | 99.1 | 5.48 | 2.22 | 47.08 | 1.74 | 1.01 | 11.83 | 12.66 | 7.66 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 77.859 | 1.9 | 1.8061 / 33.3 | element 1 |
| 2 | 38.162 | 5.5 | 1.497 / 81.5 | element 2 |
| 3 | 5579.689 | 0.2 | air |  |
| 4 | 39.435 | 4.3 | 1.60311 / 60.6 | element 3 |
| 5 | 193.345 | d5 | air |  |
| 6 | 46.636 | 1 | 1.83481 / 42.7 | element 4 |
| 7 | 10.369 | 2.7 | air |  |
| 8 | 24.826 | 0.85 | 1.7725 / 49.6 | element 5 |
| 9 | 9.988 | 3.6 | air |  |
| 10 | -22.515 | 0.8 | 1.83481 / 42.7 | element 6 |
| 11 | -340.954 | 0.12 | air |  |
| 12 | 21.755 | 2.25 | 1.92286 / 18.9 | element 7 |
| 13 | 923.134 | d13 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | 11.916 | 3.45 | 1.58313 / 59.4 | element 8, asphere |
| 16 | -84.373 | 2.8 | air |  |
| 17 | 42.19 | 1.15 | 1.60342 / 38 | element 9 |
| 18 | 13.01 | 0.3 | air |  |
| 19 | 22.098 | 0.8 | 2.0033 / 28.3 | element 10 |
| 20 | 8.458 | 2.15 | 1.71999 / 50.2 | element 11 |
| 21 | -44.763 | d21 | air |  |
| 22 | 63.02 | 1 | 1.76182 / 26.5 | element 12 |
| 23 | 58.335 | 0.6 | 1.60311 / 60.6 | element 13 |
| 24 | 18 | d24 | air |  |
| 25 | 20.91 | 4 | 1.7725 / 49.6 | element 14 |
| 26 | -10.871 | 0.6 | 1.8061 / 33.3 | element 15 |
| 27 | -48.531 | d27 | air |  |
| 28 | infinity | 0.8 | 1.51633 / 64.1 |  |
| 29 | infinity | 2.15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 15 | 0.322611 | -1.03271E-04 | -6.77678E-07 | 5.18752E-08 | -2.45955E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.15 | mm | 0.0206 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 10.49 | mm | 0.042 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 36.78 deg, position 1 | 3.85 | mm | 0.077 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 20.27 | mm | 0.0811 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 18.16 | mm | 0.0726 | printed | TABLE-US-00003 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 10.75 deg, position 2 | 3.85 | mm | 0.077 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 99.1 | mm | 0.396 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 10.34 | mm | 0.0495 | printed | TABLE-US-00003 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 2.22 deg, position 3 | 3.85 | mm | 0.077 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih_1` (calculated 3.70975): the printed height is that without distortion.
