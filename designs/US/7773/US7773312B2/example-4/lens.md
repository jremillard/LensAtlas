# Zoom lens, 7 elements, 4.69 to 22.76 mm, f/2.79 to 7

- lens: US7773312B2/example-4
- source: US7773312B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.69 to 22.76
- f_number: 2.79 to 7
- half_field_deg: 37.31 to 8.92
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 7 elements and 4 aspheric surfaces. The focal length is 4.69 to 22.76 mm at f/2.79
to 7, with a half field of 37.31 to 8.92 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d11 | d13 |
|---|---|---|---|---|---|---|
| 1 | 4.69 | 2.79 | 37.31 | 13.29 | 4.03 | 3.67 |
| 2 | 13.38 | 4.81 | 14.94 | 3.05 | 14.64 | 2.17 |
| 3 | 22.76 | 7 | 8.92 | 0.76 | 25.25 | 0.67 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 71.612 | 1.35 | 1.84862 / 40 | element 1, asphere |
| 2 | 5.028 | 2 | air | asphere |
| 3 | 8.068 | 1.33 | 1.94595 / 18 | element 2 |
| 4 | 12.04 | d4 | air |  |
| 5 | infinity | -0.49 | air | stop |
| 6 | 4.025 | 1.87 | 1.80447 / 40.9 | element 3, asphere |
| 7 | 7.339 | 0.6 | 1.71736 / 29.5 | element 4 |
| 8 | 3.374 | 0.51 | air |  |
| 9 | 8.437 | 0.5 | 1.84666 / 23.9 | element 5 |
| 10 | 4.287 | 2.02 | 1.741 / 52.6 | element 6 |
| 11 | -19.762 | d11 | air |  |
| 12 | 23.127 | 1.35 | 1.62299 / 58.2 | element 7, asphere |
| 13 | 89.039 | d13 | air |  |
| 14 | infinity | 0.72 | 1.51633 / 64.1 |  |
| 15 | infinity | 0.39 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -10.9498 | -1.04678E-04 | 1.12939E-08 | 7.6963E-08 | -7.10839E-10 |
| 2 | -2.74281 | 1.96745E-03 | -5.11685E-05 | 1.40415E-06 | -1.05844E-09 |
| 6 | -0.254664 | -2.37845E-04 | 1.45202E-06 | -6.74053E-07 | 0 |
| 12 | -13.0561 | 1.02781E-04 | -4.3829E-06 | 7.72529E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.69 | mm | 0.0188 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.39 | mm | 0.006 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 37.31 deg, position 1 | 3.57 | mm | 0.0714 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 13.38 | mm | 0.0535 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.39 | mm | 0.00669 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 14.94 deg, position 2 | 3.57 | mm | 0.0714 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 22.76 | mm | 0.091 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.39 | mm | 0.0114 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 8.92 deg, position 3 | 3.57 | mm | 0.0714 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `bf_1` (calculated 0.38364): printed BF 0.39; paraxial focus of the rounded
  data is 0.384.
- **Doubtful value** `ih_1` (calculated 3.14819): the printed height is that without distortion.
- **Doubtful value** `bf_2` (calculated 0.362154): printed BF 0.39; paraxial focus of the rounded
  data is 0.362.
- **Doubtful value** `bf_3` (calculated 0.355699): printed BF 0.39; paraxial focus of the rounded
  data is 0.356.
