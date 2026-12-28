# Zoom lens, 11 elements, 5.28 to 50.72 mm, f/2.89 to 4.21

- lens: US7307797B2/embodiment-9
- source: US7307797B2
- example: Embodiment 9, TABLE-US-00010 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.28 to 50.72
- f_number: 2.89 to 4.21
- half_field_deg: 32.99 to 3.65
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Matsushita Electric Industrial Co., Ltd. from the patent "Zoom lens system, lens
barrel, imaging device and camera". It has 11 elements and 3 aspheric surfaces. The focal length is
5.28 to 50.72 mm at f/2.89 to 4.21, with a half field of 32.99 to 3.65 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d14 | d20 | d22 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.28 | 2.89 | 32.99 | 0.7 | 16.594 | 5.2331 | 5.1335 | 0.872302 |
| 2 | 17.23 | 3.93 | 10.55 | 9.9286 | 6.2602 | 8.0229 | 12.6767 | 0.846773 |
| 3 | 50.72 | 4.21 | 3.65 | 17.4428 | 0.9 | 18.9485 | 7.1127 | 0.906811 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 35.456 | 0.9 | 1.84666 / 23.78 | element 1 |
| 2 | 21.617 | 3.7 | 1.48749 / 70.45 | element 2 |
| 3 | infinity | 0.15 | air |  |
| 4 | 24.369 | 2.7 | 1.7725 / 49.65 | element 3 |
| 5 | 109.332 | d5 | air |  |
| 6 | 109.332 | 0.63 | 1.83481 / 42.72 | element 4 |
| 7 | 6.1 | 3.5086 | air |  |
| 8 | infinity | 4.4 | 1.7725 / 49.65 |  |
| 9 | infinity | 4.4 | 1.7725 / 49.65 |  |
| 10 | infinity | 0.3059 | air |  |
| 11 | -21.324 | 0.72 | 1.60602 / 57.44 | element 5, asphere |
| 12 | 13.194 | 0.3108 | air |  |
| 13 | 22.481 | 1.5 | 1.84666 / 23.78 | element 6 |
| 14 | -39.659 | d14 | air |  |
| 15 | infinity | 0.9 | air | stop |
| 16 | 8.029 | 1.94 | 1.8061 / 40.73 | element 7 |
| 17 | 115.379 | 1.8863 | air |  |
| 18 | 10.921 | 2 | 1.66547 / 55.18 | element 8, asphere |
| 19 | -9.554 | 0.58 | 1.80518 / 25.46 | element 9 |
| 20 | 6.051 | d20 | air |  |
| 21 | 11.538 | 1.6 | 1.51835 / 70.33 | element 10, asphere |
| 22 | 39.674 | d22 | air |  |
| 23 | 10.884 | 2 | 1.48749 / 70.45 | element 11 |
| 24 | -34.597 | 2.2424 | air |  |
| 25 | infinity | 0.9 | 1.5168 / 64.2 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | 0 | 3.5604E-04 | 4.9503E-07 | 1.6624E-08 | 4.0776E-09 |
| 18 | 0 | -4.6806E-04 | -3.3313E-07 | -1.5165E-06 | 8.4085E-08 |
| 21 | 0.14744 | -6.3685E-05 | 1.5223E-06 | -1.3252E-07 | 3.0861E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.28 | mm | 0.0211 | printed | TABLE-US-00010 or the text next to it |
| f_2 | focal length | position 2 | 17.23 | mm | 0.0689 | printed | TABLE-US-00010 or the text next to it |
| f_3 | focal length | position 3 | 50.72 | mm | 0.203 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  stop.
