# Zoom lens, 6 elements, 3 to 8.8 mm, f/3.5 to 5.9

- lens: US8514495B2/table-9
- source: US8514495B2
- example: Table 9, TABLE-US-00009 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3 to 8.8
- f_number: 3.5 to 5.9
- half_field_deg: 42.2 to 14
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Hoya Corporation from the patent "Zoom lens system". It has 6 elements and 8 aspheric
surfaces. The focal length is 3 to 8.8 mm at f/3.5 to 5.9, with a half field of 42.2 to 14 degrees.
The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d9 | d11 | d13 |
|---|---|---|---|---|---|---|---|
| 1 | 3 | 3.5 | 42.2 | 7.325 | 1.994 | 1.219 | 0.999942 |
| 2 | 5.1 | 4.6 | 24.3 | 3.684 | 5.737 | 1.117 | 0.999985 |
| 3 | 8.8 | 5.9 | 14 | 0.319 | 1.139 | 9.08 | 1.000071 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -34.299 | 0.5 | 1.6968 / 55.5 | element 1 |
| 2 | 3.1 | 0.874 | air |  |
| 3 | 8.14 | 4.299 | 1.63548 / 23.9 | element 2, asphere |
| 4 | 36.158 | d4 | air | asphere |
| 5 | infinity | 0 | air | stop |
| 6 | 4.583 | 2.165 | 1.55332 / 71.7 | element 3, asphere |
| 7 | -5.406 | 0.4 | air | asphere |
| 8 | 9.827 | 0.722 | 1.60641 / 27.2 | element 4 |
| 9 | 3.673 | d9 | air |  |
| 10 | infinity | 0.975 | 1.54358 / 55.7 | element 5, asphere |
| 11 | -14.41 | d11 | air | asphere |
| 12 | 15.17 | 4.423 | 1.68893 / 31.2 | element 6, asphere |
| 13 | 11 | d13 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 2.232E-03 | 2.431E-04 | -1.565E-05 | 4.676E-06 |
| 4 | 0 | -7.383E-04 | -8.727E-05 | 1.192E-04 | -1.908E-05 |
| 6 | 0 | -3.563E-03 | 0 | 0 | 0 |
| 7 | 0 | 1.085E-03 | 0 | 0 | 0 |
| 10 | 0 | -4.295E-03 | 6.693E-04 | -1.776E-05 | 0 |
| 11 | 0 | -4.405E-03 | 4.353E-04 | 9.364E-06 | 0 |
| 12 | 0 | 5.154E-04 | -2.002E-04 | 1.794E-05 | 0 |
| 13 | 0 | 9.468E-03 | -2.045E-03 | 3.651E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 42.2 deg, position 1 | 2.3 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| f_2 | focal length | position 2 | 5.1 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 24.3 deg, position 2 | 2.3 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| f_3 | focal length | position 3 | 8.8 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 14.0 deg, position 3 | 2.3 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
