# Zoom lens, 11 elements, 49.71 to 201.95 mm, f/5.1 to 7.24

- lens: US12645058B2/example-5
- source: US12645058B2
- example: Numerical Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 49.71 to 201.95
- f_number: 5.1 to 7.24
- half_field_deg: 15.36 to 3.87
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus and
image pickup system having the same". It has 11 elements and 2 aspheric surfaces. The focal length
is 49.71 to 201.95 mm at f/5.1 to 7.24, with a half field of 15.36 to 3.87 degrees. The table gives
3 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d6 | d11 | d15 | d18 | d20 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 49.71 | 5.1 | 15.36 | 2 | 20.48 | 5.55 | 14.9 | 9.57 | 15 |
| 2 | 102.75 | 6.27 | 7.57 | 34.98 | 13.79 | 3.67 | 12.37 | 26.57 | 9.1 |
| 3 | 201.95 | 7.24 | 3.87 | 59.15 | 4.13 | 3.68 | 6.67 | 37.86 | 13.16 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 46.46 | 1.5 | 1.91082 / 35.2 | element 1 |
| 2 | 34.45 | 5.15 | 1.497 / 81.5 | element 2 |
| 3 | -575.893 | d3 | air |  |
| 4 | -55.662 | 0.8 | 1.7725 / 49.6 | element 3 |
| 5 | 15.39 | 2.23 | 2.0509 / 26.9 | element 4 |
| 6 | 28.747 | d6 | air |  |
| 7 | infinity | 0.38 | air | stop |
| 8 | 19.339 | 3.3 | 1.48749 / 70.2 | element 5 |
| 9 | -60.917 | 2.42 | air |  |
| 10 | -18.996 | 1 | 1.84666 / 23.9 | element 6 |
| 11 | -30.81 | d11 | air | asphere |
| 12 | 40.899 | 3.39 | 1.497 / 81.5 | element 7 |
| 13 | -20.594 | 3.03 | air |  |
| 14 | -20.033 | 1.9 | 1.5311 / 55.9 | element 8 |
| 15 | -31.946 | d15 | air | asphere |
| 16 | -61.564 | 1.5 | 1.89286 / 20.4 | element 9 |
| 17 | -26.333 | 0.7 | 1.7725 / 49.6 | element 10 |
| 18 | 25.922 | d18 | air |  |
| 19 | -427.813 | 2.34 | 1.58419 / 69.2 | element 11 |
| 20 | -51.504 | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 11 | 0 | 1.89753E-07 | -1.83776E-08 | 1.98799E-10 | 0 | 0 |
| 15 | 0 | 4.67419E-05 | 1.45817E-07 | -7.40629E-09 | 2.95336E-10 | -3.48988E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 49.71 | mm | 0.199 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 15 | mm | 0.06 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 15.36 deg, position 1 | 13.66 | mm | 0.273 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 102.75 | mm | 0.411 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 9.1 | mm | 0.0514 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 7.57 deg, position 2 | 13.66 | mm | 0.273 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 201.95 | mm | 0.808 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 13.16 | mm | 0.101 | printed | TABLE-US-00005 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 3.87 deg, position 3 | 13.66 | mm | 0.273 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, Abbe
  numbers.
- **Doubtful values** `ih_2` (calculated 14.1721), `ih_3` (calculated 14.1382): the printed height
  is that without distortion.
