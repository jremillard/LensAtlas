# Zoom lens, 18 elements, 12.3 to 34.5 mm

- lens: US7248416B2/table-1
- source: US7248416B2
- example: Table 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.3 to 34.5
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PENTAX Corporation from the patent "Wide-angle zoom lens system". It has 18 elements
and 3 aspheric surfaces. The focal length is 12.3 to 34.5 mm. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d11 | d16 | d22 | d30 |
|---|---|---|---|---|---|---|---|
| 1 | 12.3 | not given | not given | 26.74 | 3.14 | 10.21 | 39.239832 |
| 2 | 18 | not given | not given | 13.71 | 6.11 | 8.22 | 44.923349 |
| 3 | 34.5 | not given | not given | 2.5 | 13.01 | 2.2 | 60.52207 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 85.912 | 2.5 | 1.7432 / 49.3 | element 1, asphere |
| 2 | 24.22 | 5.11 | air |  |
| 3 | 48.112 | 1.7 | 1.72916 / 54.7 | element 2 |
| 4 | 21.41 | 6.08 | air |  |
| 5 | 478.645 | 1.94 | 1.6 / 38.5 | element 3 |
| 6 | -478.645 | 4.72 | air |  |
| 7 | -164.558 | 1.8 | 1.804 / 46.6 | element 4 |
| 8 | 33.368 | 0.1 | 1.52972 / 42.7 | element 5 |
| 9 | 33.368 | 2.05 | air | asphere |
| 10 | 29.351 | 3.29 | 1.5694 / 42.3 | element 6 |
| 11 | 139.546 | d11 | air |  |
| 12 | 45.047 | 1 | 1.84666 / 23.8 | element 7 |
| 13 | 15.951 | 4.14 | 1.55555 / 47.3 | element 8 |
| 14 | -74.903 | 0.13 | air |  |
| 15 | 24.131 | 3.82 | 1.59016 / 39.5 | element 9 |
| 16 | -45.596 | d16 | air |  |
| 17 | -56.686 | 2.23 | 1.805 / 25.4 | element 10 |
| 18 | -13.955 | 1 | 1.79904 / 40.6 | element 11 |
| 19 | 63.472 | 1.15 | air |  |
| 20 | -28.212 | 1 | 1.804 / 46.6 | element 12 |
| 21 | 15.849 | 2.82 | 1.76588 / 26.8 | element 13 |
| 22 | -68.953 | d22 | air |  |
| 23 | 37.898 | 4.55 | 1.497 / 81.6 | element 14 |
| 24 | -19.279 | 0.11 | air |  |
| 25 | -116.02 | 5.03 | 1.48749 / 70.2 | element 15 |
| 26 | -13.72 | 1 | 1.80518 / 25.4 | element 16 |
| 27 | -127.012 | 0.44 | air |  |
| 28 | -88.633 | 0.1 | 1.52972 / 42.7 | element 17, asphere |
| 29 | -88.633 | 2.92 | 1.48749 / 70.2 | element 18 |
| 30 | -23.39 | d30 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -1 | 1.2372E-05 | -1.4118E-08 | 1.442E-11 | -4.7374E-15 |
| 9 | -1 | 1.1888E-05 | -6.3772E-08 | 6.2109E-11 | 4.7949E-13 |
| 28 | -1 | -2.2881E-05 | -3.4462E-09 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.3 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 39.22 | mm | 0.157 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 18 | mm | 0.072 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 44.89 | mm | 0.18 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 34.5 | mm | 0.138 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 60.46 | mm | 0.242 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
