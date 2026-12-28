# Zoom lens, 11 elements, 6.206 to 23.033 mm, f/3.66 to 4.73

- lens: US8089702B2/embodiment-3
- source: US8089702B2
- example: Embodiment 3, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.206 to 23.033
- f_number: 3.66 to 4.73
- half_field_deg: 33.1 to 9.23
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and image pickup apparatus". It has 11
elements and 7 aspheric surfaces. The focal length is 6.206 to 23.033 mm at f/3.66 to 4.73, with a
half field of 33.1 to 9.23 degrees. The table gives 3 positions.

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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d13 | d17 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 6.206 | 3.66 | 33.105 | 0.4 | 6.854 | 7.66 | 1.066 |
| 2 | 10.656 | 3.83 | 19.558 | 3.8 | 3.454 | 4.88 | 3.845 |
| 3 | 23.033 | 4.73 | 9.233 | 6.854 | 0.4 | 0.615 | 8.111 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 34.026 | 0.75 | 1.92286 / 20.9 | element 1 |
| 2 | 10.619 | 1.55 | air |  |
| 3 | infinity | 8.1 | 1.90366 / 42.984 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 11.097 | 2.178 | 1.6935 / 53.2 | element 2, asphere |
| 6 | -21.314 | d6 | air | asphere |
| 7 | infinity | 0.6 | 1.85135 / 40.1 | element 3, asphere |
| 8 | 6.044 | 0.795 | air | asphere |
| 9 | -20.944 | 0.43 | 1.834 / 37.3 | element 4 |
| 10 | 6.271 | 1.54 | 1.84666 / 23.8 | element 5 |
| 11 | -12.075 | 0.29 | air |  |
| 12 | -6.936 | 0.43 | 1.80611 / 40.7 | element 6 |
| 13 | -74.614 | d13 | air |  |
| 14 | 13.176 | 1.401 | 1.58313 / 59.5 | element 7, asphere |
| 15 | -13.294 | 0.2 | air | asphere |
| 16 | infinity | 1.5 | air | stop |
| 17 | infinity | d17 | air |  |
| 18 | 13.245 | 2.772 | 1.58313 / 59.5 | element 8, asphere |
| 19 | -5.497 | 0.43 | 1.8061 / 33.3 | element 9 |
| 20 | -10.568 | d20 | air |  |
| 21 | 16.826 | 0.43 | 2.00069 / 25.5 | element 10 |
| 22 | 6.093 | 1.673 | air |  |
| 23 | 9.25 | 1.878 | 1.48749 / 70.4 | element 11 |
| 24 | -94.034 | 6.673 | air |  |
| 25 | infinity | 0.8 | 1.5168 / 64.2 |  |
| 26 | infinity | 3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | -0.037 | -1.198E-04 | 8.274E-08 | 3.048E-08 | -3.256E-09 |
| 6 | 0.767 | 1.587E-05 | 1.371E-06 | -2.358E-08 | -2.035E-09 |
| 7 | 0 | 8.492E-05 | -2.293E-06 | 6.614E-07 | -1.816E-08 |
| 8 | 0 | -3.211E-04 | -4.123E-07 | -5.47E-07 | 1.402E-07 |
| 14 | -1.864 | -9.157E-05 | 1.751E-06 | 3.719E-07 | 6.864E-09 |
| 15 | -1.06 | 6.838E-05 | 2.363E-06 | 1.449E-07 | 1.596E-08 |
| 18 | 0 | -1.029E-04 | 6.784E-06 | -4.228E-07 | 2.385E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.206 | mm | 0.0248 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 10.656 | mm | 0.0426 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 23.033 | mm | 0.0921 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, stop.
