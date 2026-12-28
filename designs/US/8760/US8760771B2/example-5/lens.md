# Zoom lens, 16 elements, 18.6 to 120 mm, f/3.48 to 5.88

- lens: US8760771B2/example-5
- source: US8760771B2
- example: Numerical Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.6 to 120
- f_number: 3.48 to 5.88
- half_field_deg: 36.29 to 6.49
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 16 elements and one aspheric surface. The focal length is 18.6 to 120 mm at f/3.48
to 5.88, with a half field of 36.29 to 6.49 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 21.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d13 | d15 | d18 | d27 | d29 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 18.6 | 3.48 | 36.29 | 0.9 | 24.74 | 3.31 | 7.48 | 3.56 | 35.608119 |
| 2 | 50 | 4.9 | 15.28 | 19.59 | 6.8 | 4.95 | 5.84 | 1.79 | 57.990137 |
| 3 | 120 | 5.88 | 6.49 | 38.16 | 1.53 | 9.74 | 1.05 | 1.5 | 73.12385 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1.5 | air |  |
| 2 | 95.457 | 2 | 1.84666 / 23.8 | element 1 |
| 3 | 58.651 | 7.76 | 1.497 / 81.5 | element 2 |
| 4 | 6401.039 | 0.15 | air |  |
| 5 | 52.248 | 6.39 | 1.60311 / 60.6 | element 3 |
| 6 | 239.934 | d6 | air |  |
| 7 | 165.361 | 1.45 | 1.91082 / 35.3 | element 4 |
| 8 | 15.531 | 7.54 | air |  |
| 9 | -49.402 | 1.2 | 1.7725 / 49.6 | element 5 |
| 10 | 66.413 | 0.15 | air |  |
| 11 | 30.087 | 6.94 | 1.84666 / 23.8 | element 6 |
| 12 | -34.011 | 1.1 | 1.804 / 46.6 | element 7 |
| 13 | 87.371 | d13 | air |  |
| 14 | 100.574 | 1.83 | 1.8 / 29.8 | element 8 |
| 15 | -68.699 | d15 | air |  |
| 16 | -34.22 | 0.7 | 1.90366 / 31.3 | element 9 |
| 17 | 126.844 | 1.5 | 1.84666 / 23.8 | element 10 |
| 18 | -120.827 | d18 | air |  |
| 19 | 22.762 | 3.93 | 1.51633 / 64.1 | element 11 |
| 20 | -47.446 | 0.83 | air |  |
| 21 | infinity | 3.3 | air | stop |
| 22 | 21.131 | 5.11 | 1.60311 / 60.6 | element 12 |
| 23 | -22.97 | 0.75 | 1.84666 / 23.8 | element 13 |
| 24 | 34.807 | 3.44 | air |  |
| 25 | -39.697 | 0.7 | 1.8 / 29.8 | element 14 |
| 26 | 11.148 | 3.12 | 1.84666 / 23.8 | element 15 |
| 27 | 89.644 | d27 | air |  |
| 28 | 52.726 | 3.53 | 1.68893 / 31.1 | element 16, asphere |
| 29 | -45.855 | d29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 28 | 0 | -3.62046E-05 | -6.64907E-09 | -8.20333E-10 | 3.23308E-12 | 1.82226E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.6 | mm | 0.0744 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 35.6 | mm | 0.142 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 36.29 deg, position 1 | 13.66 | mm | 0.273 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 57.97 | mm | 0.232 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 15.28 deg, position 2 | 13.66 | mm | 0.273 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 120 | mm | 0.48 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 73.1 | mm | 0.292 | printed | TABLE-US-00005 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 6.49 deg, position 3 | 13.66 | mm | 0.273 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, conic
  constants.
- **Doubtful values** `ih_1` (calculated 12.9617), `ih_2` (calculated 13.9497), `ih_3` (calculated
  14.0016): the printed height is that without distortion.
