# Zoom lens, 12 elements, 1 to 18.777 mm, f/2.87 to 4.45

- lens: US7692870B2/table-1
- source: US7692870B2
- example: Table 1, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 1 to 18.777
- f_number: 2.87 to 4.45
- half_field_deg: 37.31 to 2.19
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and imaging apparatus". It has 12
elements and 2 aspheric surfaces. The focal length is 1 to 18.777 mm at f/2.87 to 4.45, with a half
field of 37.31 to 2.19 degrees. The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d12 | d17 | d19 | d22 | d24 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 2.87 | 37.31 | 0.14 | 6.451 | 1.556 | 0.429 | 1.908 | 1.726 | 0.21957 |
| 2 | 2.486 | 3.9 | 16.215 | 2.28 | 3.66 | 0.028 | 2.143 | 1.096 | 2.538 | 0.218569 |
| 3 | 6.236 | 3.52 | 6.655 | 5.451 | 1.103 | 0.858 | 2.829 | 0.47 | 3.164 | 0.216551 |
| 4 | 18.777 | 4.45 | 2.185 | 7.602 | 0.582 | 0.515 | 3.172 | 1.951 | 1.683 | 0.211839 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.555 | 0.317 | 1.90366 / 31.1 | element 1 |
| 2 | 6.692 | 0.933 | 1.497 / 81.6 | element 2 |
| 3 | -786.073 | 0.037 | air |  |
| 4 | 6.578 | 0.528 | 1.603 / 65.5 | element 3 |
| 5 | 28.615 | d5 | air |  |
| 6 | 8.394 | 0.131 | 1.755 / 52.3 | element 4 |
| 7 | 1.493 | 0.961 | air |  |
| 8 | -5.924 | 0.112 | 1.7725 / 49.6 | element 5 |
| 9 | 4.435 | 0.088 | air |  |
| 10 | 3.04 | 0.392 | 1.92286 / 20.8 | element 6 |
| 11 | 10.735 | d11 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 2.656 | 0.746 | 1.618 / 63.4 | element 7, asphere |
| 14 | -6.005 | 0.071 | air |  |
| 15 | 2.325 | 0.339 | 1.603 / 65.5 | element 8 |
| 16 | 8.89 | 0.112 | 1.8061 / 33.3 | element 9 |
| 17 | 1.735 | d17 | air |  |
| 18 | -4.663 | 0.112 | 1.8061 / 40.7 | element 10 |
| 19 | -6.843 | d19 | air |  |
| 20 | 3.582 | 0.519 | 1.58913 / 61.3 | element 11, asphere |
| 21 | -3.41 | 0.103 | 1.92286 / 20.8 | element 12 |
| 22 | -4.897 | d22 | air |  |
| 23 | infinity | 0.267 | 1.5168 / 64.2 |  |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | -0.3727 | -8.13393E-03 | 2.28368E-04 | -1.26371E-03 | 1.00851E-03 |
| 20 | 1.5265 | -1.07877E-02 | 2.08699E-03 | -2.34305E-03 | 6.75184E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Table 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.221 | mm | 0.006 | printed | lens table of Table 1 in text.md |
| f_2 | focal length | position 2 | 2.486 | mm | 0.00994 | printed | lens table of Table 1 in text.md |
| f_3 | focal length | position 3 | 6.236 | mm | 0.0249 | printed | lens table of Table 1 in text.md |
| f_4 | focal length | position 4 | 18.777 | mm | 0.0751 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
