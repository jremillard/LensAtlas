# Zoom lens, 19 elements, 12.35 to 27.2 mm, f/4.1

- lens: US7443603B2/table-1
- source: US7443603B2
- example: Table 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 19
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.35 to 27.2
- f_number: 4.1
- half_field_deg: 50.5 to 27.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Hoya Corporation from the patent "Wide-angle zoom lens system". It has 19 elements
and 3 aspheric surfaces. The focal length is 12.35 to 27.2 mm at f/4.1, with a half field of 50.5 to
27.3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d11 | d16 | d22 | d31 |
|---|---|---|---|---|---|---|---|
| 1 | 12.35 | 4.1 | 50.5 | 22.74 | 2.92 | 16.61 | 39.106101 |
| 2 | 18 | 4.1 | 38.5 | 11.23 | 8.49 | 11.04 | 45.236983 |
| 3 | 27.2 | 4.1 | 27.3 | 3.73 | 15.71 | 3.82 | 56.217028 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 858.206 | 2.45 | 1.7859 / 44.2 | element 1 |
| 2 | -858.206 | 0.2 | air |  |
| 3 | 75.826 | 2 | 1.804 / 46.6 | element 2 |
| 4 | 18.361 | 6.2 | air |  |
| 5 | 36.116 | 2.2 | 1.52538 / 56.3 | element 3 |
| 6 | 17.815 | 10.9 | air | asphere |
| 7 | 179.763 | 0.2 | 1.52972 / 42.7 | element 4, asphere |
| 8 | 94.285 | 1.4 | 1.804 / 46.6 | element 5 |
| 9 | 21.748 | 0.67 | air |  |
| 10 | 23.242 | 4.79 | 1.6727 / 32.1 | element 6 |
| 11 | 125.165 | d11 | air |  |
| 12 | 80.962 | 1.2 | 1.80518 / 25.4 | element 7 |
| 13 | 16.554 | 4.04 | 1.59551 / 39.2 | element 8 |
| 14 | -81.31 | 1.63 | air |  |
| 15 | 27.064 | 3.48 | 1.56732 / 42.8 | element 9 |
| 16 | -52.067 | d16 | air |  |
| 17 | -1135.057 | 1.78 | 1.51633 / 64.1 | element 10, stop |
| 18 | -34.252 | 1.1 | 1.804 / 46.6 | element 11 |
| 19 | 73.268 | 1.03 | air |  |
| 20 | -40.185 | 1.1 | 1.8044 / 39.6 | element 12 |
| 21 | 19.677 | 4.13 | 1.84666 / 23.8 | element 13 |
| 22 | -81.952 | d22 | air |  |
| 23 | 35.503 | 5.98 | 1.497 / 81.6 | element 14 |
| 24 | -16.308 | 1.2 | 1.804 / 46.6 | element 15 |
| 25 | -21.919 | 0.1 | air |  |
| 26 | -948.014 | 4.68 | 1.497 / 81.6 | element 16 |
| 27 | -18.857 | 1 | 1.8061 / 33.3 | element 17 |
| 28 | 114.003 | 0.67 | air |  |
| 29 | 407.185 | 0.1 | 1.52972 / 42.7 | element 18, asphere |
| 30 | 407.185 | 3.7 | 1.48749 / 70.2 | element 19 |
| 31 | -27.3 | d31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 6 | 0 | -4.2793E-05 | -6.3602E-09 | 0 |
| 7 | 0 | 4.5876E-06 | 6.3267E-08 | 1.2729E-10 |
| 29 | 0 | -2.0106E-05 | -2.2331E-09 | 1.6723E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.35 | mm | 0.0494 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 39.1 | mm | 0.156 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 18 | mm | 0.072 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 45.23 | mm | 0.181 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 27.2 | mm | 0.109 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 56.19 | mm | 0.225 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  aspheric terms, stop.
