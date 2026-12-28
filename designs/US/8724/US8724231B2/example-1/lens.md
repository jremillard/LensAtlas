# Zoom lens, 12 elements, 5.18 to 66.05 mm, f/3.07 to 6.42

- lens: US8724231B2/example-1
- source: US8724231B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.18 to 66.05
- f_number: 3.07 to 6.42
- half_field_deg: 33.59 to 2.98
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus equipped
with same". It has 12 elements and 4 aspheric surfaces. The focal length is 5.18 to 66.05 mm at
f/3.07 to 6.42, with a half field of 33.59 to 2.98 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d12 | d20 | d22 | d24 | d26 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 5.18 | 3.07 | 33.59 | 0.5 | 18.28 | 1.36 | 4.68 | 8.1 | 2.3756 |
| 2 | 22 | 4.67 | 8.89 | 11.14 | 6.91 | 12.73 | 5.05 | 7.72 | 2.393108 |
| 3 | 66.05 | 6.42 | 2.98 | 16.87 | 4.3 | 15.29 | 10.75 | 1.97 | 2.418019 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 36.28 | 1.1 | 1.84666 / 23.8 | element 1 |
| 2 | 22.075 | 5 | 1.497 / 81.5 | element 2 |
| 3 | 3819.484 | 0.1 | air |  |
| 4 | 21.953 | 3.4 | 1.713 / 53.9 | element 3 |
| 5 | 83.784 | d5 | air |  |
| 6 | 67.363 | 1.05 | 1.84954 / 40.1 | element 4 |
| 7 | 7.239 | 2.86 | air | asphere |
| 8 | -11.608 | 0.6 | 1.883 / 40.8 | element 5 |
| 9 | 8.601 | 0.19 | air |  |
| 10 | 9.629 | 2.04 | 1.94595 / 18 | element 6 |
| 11 | -92.242 | 4.8 | air |  |
| 12 | infinity | d12 | air |  |
| 13 | 8.197 | 2.52 | 1.55332 / 71.7 | element 7, asphere |
| 14 | -83.098 | 1 | air | asphere |
| 15 | infinity | 1 | air | stop |
| 16 | 9.731 | 0.6 | 1.84666 / 23.8 | element 8 |
| 17 | 6.137 | 1.4 | air |  |
| 18 | 10.932 | 3.42 | 1.54814 / 45.8 | element 9 |
| 19 | -10.241 | 0.6 | 1.8061 / 33.3 | element 10 |
| 20 | -44.165 | d20 | air |  |
| 21 | -16.021 | 0.7 | 1.7725 / 49.6 | element 11 |
| 22 | 232.382 | d22 | air |  |
| 23 | 14.352 | 3.61 | 1.48749 / 70.2 | element 12, asphere |
| 24 | -13.063 | d24 | air |  |
| 25 | infinity | 0.8 | 1.51633 / 64.1 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | -0.26626 | 1.25506E-04 | -1.40891E-05 | 1.00423E-06 | -2.39914E-08 |
| 13 | -0.23375 | -3.57071E-05 | -1.50723E-06 | 1.80588E-08 | 0 |
| 14 | 0 | 4.19704E-05 | 0 | 0 | 0 |
| 23 | 0 | -2.08667E-04 | 1.3819E-06 | -2.20568E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.18 | mm | 0.0207 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 2.37 | mm | 0.00948 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 33.59 deg, position 1 | 3.44 | mm | 0.0688 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 22 | mm | 0.088 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 2.37 | mm | 0.011 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 8.89 deg, position 2 | 3.44 | mm | 0.0688 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 66.05 | mm | 0.264 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 2.37 | mm | 0.033 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 2.98 deg, position 3 | 3.44 | mm | 0.0688 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_1` (calculated 3.04825): the printed height is that without distortion.
- **Doubtful value** `bf_2` (calculated 2.39311): printed BF 2.37 is constant over zoom; the table's
  paraxial focus is 2.393.
- **Doubtful value** `bf_3` (calculated 2.41802): printed BF 2.37 is constant over zoom; the table's
  paraxial focus is 2.418.
