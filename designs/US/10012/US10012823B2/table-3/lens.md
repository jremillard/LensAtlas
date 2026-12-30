# Zoom lens, 8 elements, 2.4 to 11.85 mm, f/12.1 to 10.21

- lens: US10012823B2/table-3
- source: US10012823B2
- example: TABLE-US-00003 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 2.4 to 11.85
- f_number: 12.1 to 10.21
- half_field_deg: 43.2 to 7.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 8 elements and 4 aspheric surfaces. The focal length is 2.4 to 11.85 mm
at f/12.1 to 10.21, with a half field of 43.2 to 7.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d7 | d15 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 2.4 | 12.1 | 43.2 | 0.47 | 14.78 | 1.5 | 2.62733 |
| 2 | 7.58 | 32.55 | 12.1 | 8.22 | 4.25 | 4.28 | 2.62156 |
| 3 | 11.85 | 10.21 | 7.7 | 8.56 | 1.13 | 7.05 | 2.63012 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.887 | 1.5 | 1.55332 / 71.7 | element 1, asphere |
| 2 | 48.829 | d2 | air | asphere |
| 3 | 80.64 | 0.4 | 1.90043 / 37.4 | element 2 |
| 4 | 5.862 | 2.79 | air |  |
| 5 | -5.447 | 0.4 | 1.54814 / 45.8 | element 3 |
| 6 | 24.139 | 0.8 | 1.95906 / 17.5 | element 4 |
| 7 | -25.441 | d7 | air |  |
| 8 | infinity | -0.35 | air | stop |
| 9 | 4.435 | 2.15 | 1.55332 / 71.7 | element 5, asphere |
| 10 | -16.222 | 0.15 | air | asphere |
| 11 | 7.682 | 0.85 | 1.88300 / 40.8 | element 6 |
| 12 | 11.58 | 0.4 | 1.80518 / 25.4 | element 7 |
| 13 | 3.452 | 1.59 | air |  |
| 14 | 5.862 | 1.96 | 1.43700 / 95.1 | element 8 |
| 15 | -7.769 | d15 | air |  |
| 16 | infinity | 0.8 | 1.51633 / 64.1 | prism, filter or cover glass |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | -1.60374E-04 | -2.24295E-06 | -3.44704E-08 | 1.45425E-09 | 0 |
| 2 | 0 | -1.81935E-04 | -3.84578E-06 | 9.03256E-08 | 0 | 0 |
| 9 | 0 | -1.14243E-03 | -5.74163E-05 | 5.55308E-06 | -3.7731E-07 | -3.43206E-09 |
| 10 | 0 | 1.12743E-03 | -3.383E-05 | 5.23239E-06 | -3.2666E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.4 | mm | 0.0508 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 43.2 deg, position 1 | 1.58 | mm | 0.0316 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 7.58 | mm | 0.0303 | printed | TABLE-US-00003 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 12.1 deg, position 2 | 1.58 | mm | 0.0316 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 11.85 | mm | 0.0474 | printed | TABLE-US-00003 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 7.7 deg, position 3 | 1.58 | mm | 0.0316 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table at every position and real rays on the axis meet at the image
  plane.
- The table ends with a glass. A plane surface behind it is added.
