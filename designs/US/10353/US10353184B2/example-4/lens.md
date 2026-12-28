# Zoom lens, 11 elements, 9.191 to 25.233 mm, f/1.48 to 2.95

- lens: US10353184B2/example-4
- source: US10353184B2
- example: Practical Example 4, TABLE-US-00019 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.191 to 25.233
- f_number: 1.48 to 2.95
- half_field_deg: 40.75 to 17.43
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Intellectual Property Management Co., Ltd. from the patent "Zoom lens
system, imaging apparatus and camera". It has 11 elements and 10 aspheric surfaces. The focal length
is 9.191 to 25.233 mm at f/1.48 to 2.95, with a half field of 40.75 to 17.43 degrees. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 9 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d4 | d8 | d9 | d17 | d21 | d23 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 9.1915 | 1.48116 | 40.7489 | 1.4771 | 12.3498 | 10.2773 | 1.28 | 7.9575 | 1.4993 | 1.392317 |
| 2 | 15.229 | 2.90757 | 27.4742 | 7.665 | 9.4834 | 4.7667 | 1.06 | 10.0834 | 4.4378 | 1.397059 |
| 3 | 25.2328 | 2.94907 | 17.431 | 15.374 | 7.5045 | 1.04 | 1.06 | 13.8166 | 8.0463 | 1.374662 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 74.3134 | 2.4709 | 1.72916 / 54.7 | element 1 |
| 2 | -379.0818 | d2 | air |  |
| 3 | -72.0397 | 1 | 1.805 / 40.9 | element 2, asphere |
| 4 | 16.4405 | d4 | air | asphere |
| 5 | -10.2794 | 0.3 | 1.5168 / 64.2 | element 3 |
| 6 | 104.247 | 0.005 | 1.56732 / 42.8 | element 4 |
| 7 | 104.247 | 2.2199 | 2.00272 / 19.3 | element 5 |
| 8 | -36.7182 | d8 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | 14.6695 | 5.4127 | 1.55332 / 71.5 | element 6, asphere |
| 11 | -23.1826 | 1.3605 | air | asphere |
| 12 | 12.5219 | 3.6089 | 1.437 / 95.1 | element 7 |
| 13 | -64.6657 | 0.5 | air |  |
| 14 | 290.247 | 0.3 | 1.84666 / 23.8 | element 8 |
| 15 | 10.0263 | 1.8113 | air |  |
| 16 | 15.4193 | 2.5875 | 1.58575 / 59.5 | element 9, asphere |
| 17 | 84.2247 | d17 | air | asphere |
| 18 | 37.8825 | 2.5985 | 1.68893 / 31.2 | element 10, asphere |
| 19 | -24.6824 | 2.6034 | air | asphere |
| 20 | 21.0183 | 0.58 | 1.6968 / 55.5 | element 11, asphere |
| 21 | 9.6078 | d21 | air | asphere |
| 22 | infinity | 0.9 | 1.5168 / 64.2 |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | 5.52895E-05 | -2.54094E-07 | 6.97175E-10 | -8.67076E-13 | 0 |
| 4 | -0.115288 | 3.34313E-05 | -1.07505E-07 | 4.09875E-10 | -1.69993E-11 | 0 |
| 10 | 0 | -5.45223E-05 | 4.08952E-08 | -9.0326E-10 | -3.31735E-12 | 0 |
| 11 | 0 | 6.94038E-05 | -6.85222E-08 | -2.99267E-10 | -6.8642E-13 | 0 |
| 16 | 0 | 5.71127E-05 | 1.13527E-07 | 1.07656E-08 | 0 | 0 |
| 17 | 0 | 7.40379E-05 | 2.54552E-07 | 2.03115E-08 | 0 | 0 |
| 18 | 6.03182 | 4.6501E-05 | 1.15539E-06 | -7.09617E-08 | 3.39497E-10 | 3.99672E-19 |
| 19 | -8.2594 | 1.24985E-04 | -2.58047E-06 | -4.7306E-08 | 4.86309E-10 | -1.09729E-20 |
| 20 | -13.1885 | -1.98818E-03 | 4.15475E-05 | -5.65801E-07 | 4.18748E-09 | -4.70055E-22 |
| 21 | -4.18436 | -1.99607E-03 | 4.7518E-05 | -6.23475E-07 | 3.9136E-09 | 3.83457E-21 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.1915 | mm | 0.0368 | printed | TABLE-US-00019 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.39231 | mm | 0.006 | printed | TABLE-US-00019 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.7489 deg, position 1 | 6.623 | mm | 0.132 | printed | TABLE-US-00019 or the text next to it |
| f_2 | focal length | position 2 | 15.229 | mm | 0.0609 | printed | TABLE-US-00019 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.39703 | mm | 0.00761 | printed | TABLE-US-00019 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 27.4742 deg, position 2 | 7.48 | mm | 0.15 | printed | TABLE-US-00019 or the text next to it |
| f_3 | focal length | position 3 | 25.2328 | mm | 0.101 | printed | TABLE-US-00019 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1.37458 | mm | 0.0126 | printed | TABLE-US-00019 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 17.431 deg, position 3 | 7.792 | mm | 0.156 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
