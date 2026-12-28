# Zoom lens, 13 elements, 17.17 to 98.94 mm, f/1.85 to 2.85

- lens: US9952446B2/example-9
- source: US9952446B2
- example: Numerical Example 9, TABLE-US-00009 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 17.17 to 98.94
- f_number: 1.85 to 2.85
- half_field_deg: 9.91 to 1.74
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 13 elements and 2 aspheric surfaces. The focal length is 17.17 to 98.94
mm at f/1.85 to 2.85, with a half field of 9.91 to 1.74 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d12 | d19 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 17.17 | 1.85 | 9.91 | 2.5 | 20.85 | 2.93 | 5.56 |
| 2 | 47.77 | 1.99 | 3.59 | 15.33 | 8.02 | 5.44 | 3.05 |
| 3 | 98.94 | 2.85 | 1.74 | 21.94 | 1.41 | 1.44 | 7.04 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 62.266 | 4.87 | 1.48749 / 70.2 | element 1 |
| 2 | -158.537 | 0.15 | air |  |
| 3 | 25.379 | 5.14 | 1.497 / 81.5 | element 2 |
| 4 | 69.178 | 6.67 | air |  |
| 5 | 18.105 | 4.92 | 1.497 / 81.5 | element 3 |
| 6 | 134.757 | 1 | 1.834 / 37.2 | element 4 |
| 7 | 15.451 | d7 | air |  |
| 8 | 63.958 | 0.6 | 1.91082 / 35.3 | element 5 |
| 9 | 10.018 | 3.14 | air |  |
| 10 | -10.137 | 0.5 | 1.60311 / 60.6 | element 6 |
| 11 | 17.195 | 1.53 | 1.85478 / 24.8 | element 7 |
| 12 | -36.505 | d12 | air |  |
| 13 | infinity | 1.5 | air | stop |
| 14 | 11.002 | 4.11 | 1.6935 / 53.2 | element 8, asphere |
| 15 | -46.11 | 1.45 | air | asphere |
| 16 | 24.771 | 0.6 | 1.85478 / 24.8 | element 9 |
| 17 | 7.523 | 0.19 | air |  |
| 18 | 7.884 | 4.49 | 1.48749 / 70.2 | element 10 |
| 19 | -22.795 | d19 | air |  |
| 20 | 74.207 | 1.42 | 1.94595 / 18 | element 11 |
| 21 | -28.01 | 0.5 | 1.91082 / 35.3 | element 12 |
| 22 | 12.182 | d22 | air |  |
| 23 | 14.563 | 1.5 | 1.64769 / 33.8 | element 13 |
| 24 | -158.335 | 2.05 | air |  |
| 25 | infinity | 2.34 | 1.51633 / 64.1 |  |
| 26 | infinity | 3.2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 14 | -0.400247 | -2.43161E-05 | 4.87333E-07 | -1.08928E-09 | 4.32493E-11 |
| 15 | 0 | 1.06761E-04 | 1.29298E-07 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 17.17 | mm | 0.0687 | printed | TABLE-US-00009 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 6.79 | mm | 0.0272 | printed | TABLE-US-00009 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 9.91 deg, position 1 | 3 | mm | 0.06 | printed | TABLE-US-00009 or the text next to it |
| f_2 | focal length | position 2 | 47.77 | mm | 0.191 | printed | TABLE-US-00009 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 6.79 | mm | 0.0272 | printed | TABLE-US-00009 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 3.59 deg, position 2 | 3 | mm | 0.06 | printed | TABLE-US-00009 or the text next to it |
| f_3 | focal length | position 3 | 98.94 | mm | 0.396 | printed | TABLE-US-00009 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 6.79 | mm | 0.0495 | printed | TABLE-US-00009 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 1.74 deg, position 3 | 3 | mm | 0.06 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
