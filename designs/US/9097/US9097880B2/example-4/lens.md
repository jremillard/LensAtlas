# Zoom lens, 8 elements, 18.2 to 52.1 mm, f/3.61 to 6.7

- lens: US9097880B2/example-4
- source: US9097880B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.2 to 52.1
- f_number: 3.61 to 6.7
- half_field_deg: 36.77 to 14.63
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 8 elements and 3 aspheric surfaces. The focal length is 18.2 to 52.1 mm at f/3.61
to 6.7, with a half field of 36.77 to 14.63 degrees. The table gives 3 positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d5 | d12 | d14 | d16 | d20 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 18.2 | 3.61 | 36.77 | 24.56 | 1.46 | 9.07 | 2.73 | 8.7 | 0.478111 |
| 2 | 35.16 | 5.15 | 21.15 | 7.98 | 0.69 | 8.42 | 3.08 | 19.13 | 0.484681 |
| 3 | 52.1 | 6.7 | 14.63 | 2.71 | -0.07 | 8.1 | 3.26 | 29.42 | 0.432879 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 474.91 | 2 | 1.88202 / 37.2 | element 1 |
| 2 | 14.42 | 2.55 | air | asphere |
| 3 | 17.336 | 3 | 1.92286 / 20.9 | element 2 |
| 4 | 32.217 | d4 | air |  |
| 5 | infinity | d5 | air | stop |
| 6 | 10.51 | 3 | 1.6935 / 53.2 | element 3, asphere |
| 7 | 28.553 | 0.22 | air |  |
| 8 | 14.847 | 2.9 | 1.55332 / 71.7 | element 4 |
| 9 | -22.268 | 0.7 | 1.76182 / 26.5 | element 5 |
| 10 | 30.733 | 0.87 | air |  |
| 11 | -86.184 | 0.9 | 1.7433 / 49.3 | element 6 |
| 12 | -1723.71 | d12 | air | asphere |
| 13 | 452.22 | 2 | 1.80518 / 25.4 | element 7 |
| 14 | -36.074 | d14 | air |  |
| 15 | -14.559 | 0.9 | 1.804 / 46.6 | element 8 |
| 16 | -40.088 | d16 | air |  |
| 17 | infinity | 1.2 | 1.51633 / 64.1 |  |
| 18 | infinity | 0.5 | air |  |
| 19 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | 9.36719E-07 | -3.21408E-08 | 1.76026E-10 | -2.59875E-12 |
| 6 | 0 | 4.22453E-05 | 4.59342E-07 | 1.33646E-08 | 0 |
| 12 | 0 | 3.16055E-04 | 2.64693E-06 | 1.15951E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.2 | mm | 0.0728 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.5 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 36.77 deg, position 1 | 13.6 | mm | 0.272 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 35.16 | mm | 0.141 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.5 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 21.15 deg, position 2 | 13.6 | mm | 0.272 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 52.1 | mm | 0.208 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.5 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 14.63 deg, position 3 | 13.6 | mm | 0.272 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_1` (calculated 11.691): the printed height is that without distortion.
- **Doubtful value** `bf_3` (calculated 0.432879): printed BF 0.50, table's paraxial focus at tele
  is 0.433 (rounding of spaces and radii).
