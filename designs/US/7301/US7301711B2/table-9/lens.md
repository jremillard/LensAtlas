# Zoom lens, 16 elements, 16.48 to 48.5 mm, f/2.9

- lens: US7301711B2/table-9
- source: US7301711B2
- example: Table 9, TABLE-US-00009 in text.md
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
| 1 | 16.48 | 2.9 | 42 | 3.1 | 18.95 | 5.67 | 39.005966 |
| 2 | 28 | 2.9 | 26.8 | 18.08 | 8.14 | 3.36 | 51.1116 |
| 3 | 48.5 | 2.9 | 16.2 | 36.61 | 1.5 | 2 | 65.4806 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 252.376 | 2.4 | 1.84666 / 23.8 | element 1 |
| 2 | 96.113 | 6.24 | 1.713 / 53.9 | element 2 |
| 3 | 1178.869 | 0.2 | air |  |
| 4 | 64.274 | 4.92 | 1.7725 / 49.6 | element 3 |
| 5 | 128.561 | d5 | air |  |
| 6 | 57.405 | 0.1 | 1.52972 / 42.7 | element 4, asphere |
| 7 | 44.29 | 1.45 | 1.83481 / 42.7 | element 5 |
| 8 | 13.425 | 6.6 | air |  |
| 9 | -50.307 | 1.2 | 1.83481 / 42.7 | element 6 |
| 10 | 38.535 | 0.4 | air |  |
| 11 | 27.886 | 6.33 | 1.64769 / 33.8 | element 7 |
| 12 | -40.569 | 1.15 | air |  |
| 13 | -22.568 | 1.2 | 1.804 / 46.6 | element 8 |
| 14 | 52.59 | 3.43 | 1.84666 / 23.8 | element 9 |
| 15 | -52.59 | d15 | air |  |
| 16 | infinity | 2.4 | air | stop in the patent, stop |
| 17 | 53.231 | 3.86 | 1.497 / 81.6 | 16 in the patent, element 10 |
| 18 | -109.498 | 0.81 | air | 17 in the patent |
| 19 | 33.281 | 6.59 | 1.58636 / 60.9 | 18 in the patent, element 11 |
| 20 | -70.753 | 4.37 | air | 19 in the patent, asphere |
| 21 | -22.486 | 1.25 | 1.834 / 37.2 | 20 in the patent, element 12 |
| 22 | 2576.841 | d22 | air | 21 in the patent |
| 23 | 37.054 | 7.71 | 1.497 / 81.6 | 22 in the patent, element 13 |
| 24 | -37.054 | 0.2 | air | 23 in the patent |
| 25 | 30214.658 | 1.2 | 1.80518 / 25.4 | 24 in the patent, element 14 |
| 26 | 66.294 | 4.5 | 1.48749 / 70.2 | 25 in the patent, element 15 |
| 27 | -66.294 | 0.3 | air | 26 in the patent |
| 28 | -500 | 3.73 | 1.58636 / 60.9 | 27 in the patent, element 16, asphere |
| 29 | -69.895 | d29 | air | 28 in the patent, asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 6 | 0 | 1.7237E-05 | -3.5923E-08 | 8.6357E-11 |
| 20 | 0 | -8.752E-06 | -2.7625E-08 | 0 |
| 28 | 0 | -1.9706E-05 | -1.497E-08 | 9.9911E-11 |
| 29 | 0 | 1.2475E-06 | 8.1231E-09 | 1.3513E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.48 | mm | 0.0659 | printed | TABLE-US-00009 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 39 | mm | 0.156 | printed | TABLE-US-00009 or the text next to it |
| f_2 | focal length | position 2 | 28 | mm | 0.112 | printed | TABLE-US-00009 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 51.11 | mm | 0.204 | printed | TABLE-US-00009 or the text next to it |
| f_3 | focal length | position 3 | 48.5 | mm | 0.194 | printed | TABLE-US-00009 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 65.47 | mm | 0.262 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: positions, number of
  surfaces.
- The middle d5 is printed as 13.08, which gives f = 26.7 and does not fit; it is read as 18.08.
