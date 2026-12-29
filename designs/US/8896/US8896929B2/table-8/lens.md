# Zoom lens, 14 elements, 1 to 1.7 mm, f/2.2 to 2.73

- lens: US8896929B2/table-8
- source: US8896929B2
- example: Table 8, TABLE-US-00008 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 1.7
- f_number: 2.2 to 2.73
- half_field_deg: 11.1 to 6.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM Corporation from the patent "Projection zoom lens and projection type
display device". It has 14 elements with spherical surfaces only. The focal length is 1 to 1.7 mm at
f/2.2 to 2.73, with a half field of 11.1 to 6.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d12 | d16 | d20 | d24 | d28 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 2.2 | 11.1 | 0.5123 | 0.0099 | 0.1864 | 0.3403 | 0.0101 | 0.000414 |
| 2 | 1.304 | 2.47 | 8.5 | 0.2655 | 0.0417 | 0.1888 | 0.3052 | 0.2577 | 0.000539 |
| 3 | 1.7 | 2.73 | 6.5 | 0.0411 | 0.1517 | 0.1371 | 0.1679 | 0.5612 | 0.000415 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.2633 | 0.1084 | 1.713 / 53.87 | element 1 |
| 2 | -10.4974 | 0.1354 | air |  |
| 3 | 1.9906 | 0.0406 | 1.497 / 81.54 | element 2 |
| 4 | 0.875 | 0.1815 | air |  |
| 5 | -1.0952 | 0.0272 | 1.7432 / 49.34 | element 3 |
| 6 | 0.6091 | 0.0523 | 1.80518 / 25.42 | element 4 |
| 7 | 1.225 | d7 | air |  |
| 8 | 1.0884 | 0.0227 | 1.80518 / 25.42 | element 5 |
| 9 | 0.5404 | 0.1178 | 1.618 / 63.33 | element 6 |
| 10 | -2.5711 | 0.0018 | air |  |
| 11 | 0.5761 | 0.1079 | 1.497 / 81.54 | element 7 |
| 12 | -2.1995 | d12 | air |  |
| 13 | 0.4 | 0.0573 | 1.67003 / 47.23 | element 8 |
| 14 | 0.493 | 0.0351 | air |  |
| 15 | 1.33 | 0.0216 | 1.58144 / 40.75 | element 9 |
| 16 | 0.3267 | d16 | air |  |
| 17 | -0.3477 | 0.0181 | 1.54814 / 45.79 | element 10 |
| 18 | -29.302 | 0.045 | air |  |
| 19 | 3.6496 | 0.0556 | 1.801 / 34.97 | element 11 |
| 20 | -0.5268 | d20 | air |  |
| 21 | -0.3358 | 0.0235 | 1.60342 / 38.03 | element 12 |
| 22 | 1.3002 | 0.0402 | air |  |
| 23 | 1.7202 | 0.1096 | 1.62041 / 60.29 | element 13 |
| 24 | -0.4595 | d24 | air |  |
| 25 | 0.866 | 0.0593 | 1.713 / 53.87 | element 14 |
| 26 | -31.268 | 0.1531 | air |  |
| 27 | infinity | 0.4269 | 1.51633 / 64.14 |  |
| 28 | infinity | d28 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | TABLE-US-00008 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 0.435 | mm | 0.006 | printed | TABLE-US-00008 or the text next to it |
| f_2 | focal length | position 2 | 1.304 | mm | 0.006 | printed | TABLE-US-00008 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 0.435 | mm | 0.006 | printed | TABLE-US-00008 or the text next to it |
| f_3 | focal length | position 3 | 1.7 | mm | 0.051 | printed | TABLE-US-00008 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 0.435 | mm | 0.006 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
