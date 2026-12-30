# Zoom lens, 16 elements, 16.48 to 48.5 mm, f/2.9

- lens: US7301711B2/table-11
- source: US7301711B2
- example: Table 11, TABLE-US-00011 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.48 to 48.5
- f_number: 2.9
- half_field_deg: 42 to 16.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PENTAX Corporation from the patent "Fast zoom lens system". It has 16 elements and 4
aspheric surfaces. The focal length is 16.48 to 48.5 mm at f/2.9, with a half field of 42 to 16.2
degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d15 | d22 | d29 |
|---|---|---|---|---|---|---|---|
| 1 | 16.48 | 2.9 | 42 | 3.1 | 18.36 | 5.39 | 39.002704 |
| 2 | 28 | 2.9 | 26.7 | 17.89 | 7.91 | 2.8 | 51.004254 |
| 3 | 48.5 | 2.9 | 16.2 | 36.27 | 1.5 | 1.27 | 65.080874 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 228.853 | 2.4 | 1.84666 / 23.8 | element 1 |
| 2 | 90.908 | 6.36 | 1.713 / 53.9 | element 2 |
| 3 | 868.199 | 0.2 | air |  |
| 4 | 66.977 | 4.95 | 1.7725 / 49.6 | element 3 |
| 5 | 143.503 | d5 | air |  |
| 6 | 69.698 | 0.1 | 1.52972 / 42.7 | element 4, asphere |
| 7 | 50.745 | 1.45 | 1.83481 / 42.7 | element 5 |
| 8 | 13.792 | 6.68 | air |  |
| 9 | -48.189 | 1.2 | 1.83481 / 42.7 | element 6 |
| 10 | 44.128 | 0.34 | air |  |
| 11 | 29.394 | 6.7 | 1.64769 / 33.8 | element 7 |
| 12 | -39.787 | 1.14 | air |  |
| 13 | -22.186 | 1.2 | 1.804 / 46.6 | element 8 |
| 14 | 50.962 | 3.51 | 1.84666 / 23.8 | element 9 |
| 15 | -50.962 | d15 | air |  |
| 16 | infinity | 2.4 | air | stop in the patent, stop |
| 17 | 55.754 | 3.71 | 1.497 / 81.6 | 16 in the patent, element 10 |
| 18 | -122.733 | 0.2 | air | 17 in the patent |
| 19 | 34.402 | 6.4 | 1.58636 / 60.9 | 18 in the patent, element 11 |
| 20 | -67.745 | 4.82 | air | 19 in the patent, asphere |
| 21 | -22.339 | 1.25 | 1.834 / 37.2 | 20 in the patent, element 12 |
| 22 | 719.208 | d22 | air | 21 in the patent |
| 23 | 35.999 | 8.16 | 1.497 / 81.6 | 22 in the patent, element 13 |
| 24 | -35.999 | 0.62 | air | 23 in the patent |
| 25 | 1796.044 | 1.2 | 1.80518 / 25.4 | 24 in the patent, element 14 |
| 26 | 62.947 | 4.67 | 1.48749 / 70.2 | 25 in the patent, element 15 |
| 27 | -62.947 | 0.3 | air | 26 in the patent |
| 28 | -500 | 4.77 | 1.58636 / 60.9 | 27 in the patent, element 16, asphere |
| 29 | -65.096 | d29 | air | 28 in the patent, to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 6 | 0 | 1.7834E-05 | -2.4983E-08 | 8.4108E-11 |
| 20 | 0 | -6.7065E-06 | -2.73E-08 | 0 |
| 28 | 0 | -2.0218E-05 | -2.73E-08 | 1.0251E-10 |
| 29 | 0 | -1.691E-07 | -4.1153E-10 | 1.4111E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.48 | mm | 0.0659 | printed | TABLE-US-00011 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 39 | mm | 0.156 | printed | TABLE-US-00011 or the text next to it |
| f_2 | focal length | position 2 | 28 | mm | 0.112 | printed | TABLE-US-00011 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 50.99 | mm | 0.204 | printed | TABLE-US-00011 or the text next to it |
| f_3 | focal length | position 3 | 48.5 | mm | 0.194 | printed | TABLE-US-00011 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 65.07 | mm | 0.26 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  number of surfaces.
- A6 of surface 29: the patent prints -4.1153e-09. With that number rays don't focus. With
  -4.1153e-10 they do, at all positions, so the printed number is a misprint and -4.1153e-10 is
  used.
