# Zoom lens, 9 elements, 20.62 to 48.52 mm, f/3.57 to 5.88

- lens: US8462444B2/table-3
- source: US8462444B2
- example: Table 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 20.62 to 48.52
- f_number: 3.57 to 5.88
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Samsung Electronics Co., Ltd. from the patent "Compact zoom lens". It has 9 elements
and 2 aspheric surfaces. The focal length is 20.62 to 48.52 mm at f/3.57 to 5.88. The table gives 3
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
| 1 | 20.62 | 3.57 | 16.8337 | 2.48847 | 5.02005 | 20.78755 | 1.18213 |
| 2 | 31.63 | 4.47 | 7.30837 | 3.95412 | 3.5544 | 29.56902 | 1.1226 |
| 3 | 48.52 | 5.88 | 1.29865 | 6.00847 | 1.50005 | 42.47601 | 1.0587 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 47.87200 | 1.2 | 1.74330 / 49.22 | element 1 |
| 2 | 13.27800 | 5.69 | air |  |
| 3 | -76.89900 | 1.2 | 1.52470 / 56.24 | element 2 |
| 4 | 41.98600 | 0.41 | air | asphere |
| 5 | 25.23800 | 2.4 | 1.92286 / 20.88 | element 3 |
| 6 | 50.46600 | d6 | air |  |
| 7 | 20.20000 | 2.48 | 1.48749 / 70.44 | element 4 |
| 8 | -44.10200 | 1.1 | air |  |
| 9 | 16.09700 | 3.72 | 1.63854 / 55.45 | element 5 |
| 10 | -71.17200 | 1.2 | 1.84666 / 23.78 | element 6 |
| 11 | 29.01700 | d11 | air |  |
| 12 | -42.24100 | 0.7 | 1.49700 / 81.61 | element 7 |
| 13 | 53.85100 | d13 | air |  |
| 14 | 28.68900 | 3.5 | 1.52470 / 56.24 | element 8 |
| 15 | -25.15600 | 1.49 | air | asphere |
| 16 | -19.95200 | 1.1 | 1.58913 / 61.25 | element 9 |
| 17 | -72.06500 | d17 | air |  |
| 18 | infinity | 2 | 1.51680 / 64.20 | prism, filter or cover glass |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | 0 | -2.68622E-06 | 1.24533E-08 | -4.00652E-10 |
| 15 | 0 | 9.85382E-05 | 2.1736E-07 | 2.88136E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 20.62 | mm | 0.0825 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 31.63 | mm | 0.127 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 48.52 | mm | 0.194 | printed | TABLE-US-00003 or the text next to it |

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
