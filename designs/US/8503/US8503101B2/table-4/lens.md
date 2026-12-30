# Zoom lens, 10 elements, 1.8 to 106.86 mm, f/2.06 to 6.09

- lens: US8503101B2/table-4
- source: US8503101B2
- example: TABLE-US-00004 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1.8 to 106.86
- f_number: 2.06 to 6.09
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus equipped
with zoom lens". It has 10 elements and 3 aspheric surfaces. The focal length is 1.8 to 106.86 mm at
f/2.06 to 6.09. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d5 | d12 | d15 | d18 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 1.8 | 2.06 | 0.39 | 21.83 | 9.59 | 6.45 | 2.16846 |
| 2 | 20.45 | 2.57 | 16.38 | 5.84 | 3.63 | 12.42 | 2.16414 |
| 3 | 106.86 | 6.09 | 20.38 | 1.84 | 13.99 | 2.05 | 2.15342 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 44.181 | 1 | 2.0033 / 28.3 | element 1 |
| 2 | 17.248 | 4.44 | 1.497 / 81.5 | element 2 |
| 3 | -132.579 | 0.15 | air |  |
| 4 | 19.107 | 3.4 | 1.83481 / 42.7 | element 3 |
| 5 | 243.367 | d5 | air |  |
| 6 | 36.854 | 0.5 | 2.0033 / 28.3 | element 4 |
| 7 | 3.577 | 1.96 | air |  |
| 8 | -10.894 | 0.5 | 2.0033 / 28.3 | element 5 |
| 9 | 45.665 | 0.1 | air |  |
| 10 | 8.141 | 1.8 | 1.94595 / 18.0 | element 6 |
| 11 | -10.321 | 0.5 | 1.883 / 40.8 | element 7 |
| 12 | 18.318 | d12 | air |  |
| 13 | infinity | 0.15 | air | stop |
| 14 | 9.562 | 1.36 | 1.58313 / 59.4 | element 8, asphere |
| 15 | 43.182 | d15 | air | asphere |
| 16 | 16.444 | 2.44 | 1.58313 / 59.4 | element 9, asphere |
| 17 | -5.903 | 0.5 | 1.94595 / 18.0 | element 10 |
| 18 | -8.738 | d18 | air |  |
| 19 | infinity | 1.89 | 1.51633 / 64.2 | prism, filter or cover glass |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 14 | 0.216118 | 4.69607E-04 | 4.90912E-05 | 1.7315E-07 | 2.61798E-08 |
| 15 | 6.98905 | 8.7832E-04 | 4.01259E-05 | 2.6551E-06 | -3.49292E-08 |
| 16 | 0.505978 | -2.42671E-04 | -1.55001E-07 | 1.08712E-07 | -3.39122E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1.8 | mm | 0.0084 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 20.45 | mm | 0.0818 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 106.86 | mm | 0.427 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table at every position and real rays on the axis meet at the image
  plane.
- The table ends with a glass. A plane surface behind it is added.
