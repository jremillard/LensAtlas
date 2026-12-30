# Zoom lens, 9 elements, 20.52 to 48.52 mm, f/3.58 to 5.85

- lens: US8462444B2/table-1
- source: US8462444B2
- example: Table 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 20.52 to 48.52
- f_number: 3.58 to 5.85
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Samsung Electronics Co., Ltd. from the patent "Compact zoom lens". It has 9 elements
and 1 aspheric surface. The focal length is 20.52 to 48.52 mm at f/3.58 to 5.85. The table gives 3
positions.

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
- Field: not given.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d6 | d11 | d13 | d17 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 20.52 | 3.58 | 18.52235 | 2.96086 | 4.96302 | 21.12195 | 1.25219 |
| 2 | 31.55 | 4.47 | 8.07158 | 4.31211 | 3.61178 | 29.78063 | 1.19681 |
| 3 | 48.52 | 5.85 | 1.50189 | 6.27206 | 1.65182 | 42.4551 | 1.13287 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 43.50000 | 1.2 | 1.74330 / 49.22 | element 1 |
| 2 | 13.18900 | 5.92 | air |  |
| 3 | -52.93200 | 1.2 | 1.65844 / 50.85 | element 2 |
| 4 | 100.00000 | 0.22 | air |  |
| 5 | 28.26000 | 2.36 | 1.92286 / 20.88 | element 3 |
| 6 | 64.81700 | d6 | air |  |
| 7 | 23.09400 | 2.55 | 1.48749 / 70.44 | element 4 |
| 8 | -31.89000 | 0.51 | air |  |
| 9 | 15.38600 | 3.72 | 1.63854 / 55.45 | element 5 |
| 10 | -183.00000 | 1.2 | 1.84666 / 23.78 | element 6 |
| 11 | 23.71700 | d11 | air |  |
| 12 | -26.00000 | 0.94 | 1.49700 / 81.61 | element 7 |
| 13 | 106.90000 | d13 | air |  |
| 14 | 34.00000 | 3.5 | 1.51424 / 63.88 | element 8 |
| 15 | -24.90000 | 1.17 | air | asphere |
| 16 | -27.82700 | 1.1 | 1.51680 / 64.20 | element 9 |
| 17 | -183.00000 | d17 | air |  |
| 18 | infinity | 2 | 1.51680 / 64.20 | prism, filter or cover glass |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 15 | 0 | 9.51937E-05 | 2.44053E-07 | 1.92516E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 20.52 | mm | 0.0821 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 31.55 | mm | 0.126 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 48.52 | mm | 0.194 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table at every position and real rays on the axis meet at the image
  plane.
- The table prints 1 for the last distance. The rays do not meet there at every position, so the
  paraxial focus is used here. The printed distance may be one of a cover glass, of one position
  only or of another focus setting.
- The patent prints other settings, for example for a near object, in a further table. They were not
  read.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, 5, 6,
  7, 8, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20.
