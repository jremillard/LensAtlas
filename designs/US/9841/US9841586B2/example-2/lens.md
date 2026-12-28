# Camera lens, 7 elements, 24.217 mm, f/1.76

- lens: US9841586B2/example-2
- source: US9841586B2
- example: Numerical Example 2, TABLE-US-00008 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 24.217
- f_number: 1.76
- half_field_deg: 24.36
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by PANASONIC INTELLECTUAL PROPERTY MANAGEMENT CO., LTD. from the patent "Single focal
length lens system, interchangeable lens apparatus, and camera system". It has 7 elements and 4
aspheric surfaces. The focal length is 24.217 mm at f/1.76, with a half field of 24.36 degrees.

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
- Half field: 24.3618 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.0272 | 4.878 | 1.90366 / 31.3 | element 1 |
| 2 | 94.7972 | 3.1749 | air |  |
| 3 | 55.6591 | 1.2 | 1.497 / 81.6 | element 2 |
| 4 | 8.9143 | 8.548 | air |  |
| 5 | infinity | 5.7668 | air | stop |
| 6 | -14.4347 | 1 | 1.75211 / 25 | element 3 |
| 7 | 41.973 | 4.8252 | 1.7725 / 49.6 | element 4 |
| 8 | -16.8933 | 0.15 | air |  |
| 9 | 22.0096 | 9.0332 | 1.52996 / 55.8 | element 5, asphere |
| 10 | -15.8113 | 1.9 | air | asphere |
| 11 | -86.9592 | 1.4 | 1.6355 / 23.9 | element 6, asphere |
| 12 | 17.632 | 6.3016 | air | asphere |
| 13 | 25.9364 | 5.1822 | 1.94595 / 18 | element 7 |
| 14 | 220.0889 | 11.43 | air |  |
| 15 | infinity | 4.2 | 1.5168 / 64.2 |  |
| 16 | infinity | 1.01429 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 9 | 0 | -2.86768E-05 | -5.27238E-08 | 5.67553E-11 | -2.80993E-12 | 0 |
| 10 | 0 | 6.69403E-05 | -5.91281E-08 | 0 | 0 | 0 |
| 11 | 0.00000000000000228019 | 5.73625E-06 | 6.21066E-07 | -7.51177E-09 | 2.85176E-11 | 2.28019E-15 |
| 12 | 0.726541 | -2.96497E-05 | 6.16921E-07 | -7.30393E-09 | 1.96498E-11 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 24.2168 | mm | 0.0969 | printed | TABLE-US-00008 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 1.01426 | mm | 0.0121 | printed | TABLE-US-00008 or the text next to it |
| ih | image height of the chief ray, magnitude | 24.3618 deg | 10.815 | mm | 0.216 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
