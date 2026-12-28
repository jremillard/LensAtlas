# Zoom lens, 12 elements, 5 to 69.97 mm, f/3.5 to 5.74

- lens: US9042031B2/example-1
- source: US9042031B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5 to 69.97
- f_number: 3.5 to 5.74
- half_field_deg: 34.29 to 3.17
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 12 elements and 4 aspheric surfaces. The focal length is 5 to 69.97 mm at f/3.5 to
5.74, with a half field of 34.29 to 3.17 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d13 | d21 | d24 | d28 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 5 | 3.5 | 34.29 | 0.8 | 7.42 | 18.5 | 10.75 | 5.94 | 0.50476 |
| 2 | 25.18 | 5.07 | 8.75 | 13.48 | 1.79 | 3.2 | 16.37 | 15.62 | 0.501648 |
| 3 | 69.97 | 5.74 | 3.17 | 20.8 | 0.8 | 0.5 | 29.64 | 5.05 | 0.48806 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 37.537 | 1.1 | 1.84666 / 23.8 | element 1 |
| 2 | 22.47 | 4 | 1.497 / 81.5 | element 2 |
| 3 | 228.496 | 0.1 | air |  |
| 4 | 25.888 | 2.4 | 1.7725 / 49.6 | element 3 |
| 5 | 124.99 | d5 | air |  |
| 6 | -435.582 | 1.05 | 1.85135 / 40.1 | element 4, asphere |
| 7 | 6.547 | 3.81 | air | asphere |
| 8 | -14.224 | 0.6 | 1.883 / 40.8 | element 5 |
| 9 | 49.116 | 0.1 | air |  |
| 10 | 22.089 | 1.5 | 2.10205 / 16.8 | element 6 |
| 11 | -79.831 | d11 | air |  |
| 12 | infinity | 8.5 | 1.834 / 37.2 |  |
| 13 | infinity | d13 | air |  |
| 14 | 9.864 | 2.3 | 1.55332 / 71.7 | element 7, asphere |
| 15 | 1571.669 | 1 | air | asphere |
| 16 | infinity | 1 | air | stop |
| 17 | 12.036 | 0.6 | 1.84666 / 23.8 | element 8 |
| 18 | 8.538 | 1.71 | air |  |
| 19 | 49.26 | 2.1 | 1.48749 / 70.2 | element 9 |
| 20 | -9.072 | 0.6 | 1.883 / 40.8 | element 10 |
| 21 | -14.067 | d21 | air |  |
| 22 | 16.357 | 1.45 | 1.48749 / 70.2 | element 11 |
| 23 | -227.6 | 0.7 | 1.84666 / 23.8 | element 12 |
| 24 | 101.004 | d24 | air |  |
| 25 | infinity | 0.3 | 1.51633 / 64.1 |  |
| 26 | infinity | 1.6 | air |  |
| 27 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 28 | infinity | d28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 6 | -474.765 | 2.18876E-05 | 0 | 0 |
| 7 | 0.0215394 | -6.54389E-05 | 0 | 0 |
| 14 | -1.47175 | 1.0378E-04 | 7.69273E-07 | 1.06577E-08 |
| 15 | 178907 | 2.60764E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.5 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 34.29 deg, position 1 | 3.41 | mm | 0.0682 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 25.18 | mm | 0.101 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.5 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 8.75 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 69.97 | mm | 0.28 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.5 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 3.17 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_1` (calculated 3.04248): the printed height is that without distortion.
