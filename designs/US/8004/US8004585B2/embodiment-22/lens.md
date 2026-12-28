# Zoom lens, 12 elements, 12.369 to 58.199 mm, f/3.57 to 5.78

- lens: US8004585B2/embodiment-22
- source: US8004585B2
- example: Embodiment 22, TABLE-US-00086 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.369 to 58.199
- f_number: 3.57 to 5.78
- half_field_deg: 43.45 to 10.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, interchangeable lens
apparatus and camera system". It has 12 elements and 4 aspheric surfaces. The focal length is 12.369
to 58.199 mm at f/3.57 to 5.78, with a half field of 43.45 to 10.5 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d13 | d17 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 12.3694 | 3.56734 | 43.4525 | 0.8 | 15.3235 | 2.3385 | 4.1662 | 14.251624 |
| 2 | 26.8235 | 4.75407 | 21.9127 | 12.2022 | 6.3161 | 4.5843 | 1.575 | 25.648496 |
| 3 | 58.1992 | 5.78285 | 10.503 | 26.0988 | 1.2987 | 3.8822 | 1.1381 | 38.096203 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 103.9551 | 1.2 | 1.84666 / 23.8 | element 1 |
| 2 | 52.0329 | 3.5059 | 1.72916 / 54.7 | element 2 |
| 3 | 259.3739 | 0.1 | air |  |
| 4 | 44.1229 | 3.3166 | 1.72916 / 54.7 | element 3 |
| 5 | 138.9186 | d5 | air |  |
| 6 | 35 | 0.7 | 1.90366 / 31.3 | element 4 |
| 7 | 9.0908 | 5.723 | air |  |
| 8 | -20.8704 | 1.1 | 1.68966 / 53 | element 5, asphere |
| 9 | 25.4761 | 0.4852 | air |  |
| 10 | 20.6147 | 2.0562 | 1.94595 / 18 | element 6 |
| 11 | 222.9076 | d11 | air |  |
| 12 | 43.0046 | 1.5948 | 1.66547 / 55.2 | element 7, asphere |
| 13 | -28.2811 | d13 | air | asphere |
| 14 | infinity | 0.8 | air | stop |
| 15 | 9.5442 | 3.669 | 1.5168 / 64.2 | element 8 |
| 16 | -28.877 | 0.606 | 1.80611 / 40.7 | element 9 |
| 17 | 11.9027 | d17 | air |  |
| 18 | 12.9273 | 3.2995 | 1.48749 / 70.4 | element 10 |
| 19 | -19.1467 | 2.6261 | air |  |
| 20 | -63.906 | 1.1 | 1.84666 / 23.8 | element 11, asphere |
| 21 | 19.0198 | 4.4541 | air |  |
| 22 | 23.6682 | 2.7876 | 1.71736 / 29.5 | element 12 |
| 23 | -500 | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 8 | 0 | 6.10086E-06 | -2.02053E-07 | -2.99368E-09 | 0 | 0 |
| 12 | 0 | -1.33328E-05 | 5.11687E-07 | 4.90565E-08 | 0 | 0 |
| 13 | 0 | 1.10487E-05 | 9.31836E-08 | 5.77089E-08 | 0 | 0 |
| 20 | 0 | -1.39315E-04 | -2.38804E-06 | 4.02673E-08 | -1.43563E-09 | 1.91908E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.3694 | mm | 0.0495 | printed | TABLE-US-00086 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 14.25166 | mm | 0.057 | printed | TABLE-US-00086 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 43.4525 deg, position 1 | 11 | mm | 0.22 | printed | TABLE-US-00086 or the text next to it |
| f_2 | focal length | position 2 | 26.8235 | mm | 0.107 | printed | TABLE-US-00086 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 25.64873 | mm | 0.103 | printed | TABLE-US-00086 or the text next to it |
| f_3 | focal length | position 3 | 58.1992 | mm | 0.233 | printed | TABLE-US-00086 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 38.0969 | mm | 0.152 | printed | TABLE-US-00086 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
