# Zoom lens, 12 elements, 4.92 to 47.23 mm, f/2.89 to 4.14

- lens: US7307797B2/embodiment-7
- source: US7307797B2
- example: Embodiment 7, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.92 to 47.23
- f_number: 2.89 to 4.14
- half_field_deg: 30.86 to 3.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Matsushita Electric Industrial Co., Ltd. from the patent "Zoom lens system, lens
barrel, imaging device and camera". It has 12 elements and 3 aspheric surfaces. The focal length is
4.92 to 47.23 mm at f/2.89 to 4.14, with a half field of 30.86 to 3.4 degrees. The table gives 3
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

| position | focal length | F-number | half field (deg) | d5 | d14 | d20 | d22 | d27 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.92 | 2.89 | 30.86 | 1.5464 | 16.3815 | 4.6854 | 7.7435 | 0.938289 |
| 2 | 15.29 | 3.95 | 10.37 | 9.1215 | 5.8973 | 7.5676 | 15.3457 | 0.90387 |
| 3 | 47.23 | 4.14 | 3.4 | 17.0304 | 1.29 | 17.2043 | 10.3157 | 0.945909 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 35.978 | 0.86 | 1.84666 / 23.78 | element 1 |
| 2 | 21.193 | 4.042 | 1.48749 / 70.45 | element 2 |
| 3 | infinity | 0.129 | air |  |
| 4 | 21.418 | 2.666 | 1.7725 / 49.65 | element 3 |
| 5 | 83.587 | d5 | air |  |
| 6 | 83.587 | 0.559 | 1.83481 / 42.72 | element 4 |
| 7 | 5.332 | 3.013 | air |  |
| 8 | infinity | 3.87 | 1.62299 / 58.17 |  |
| 9 | infinity | 3.87 | 1.62299 / 58.17 |  |
| 10 | infinity | 0.3716 | air |  |
| 11 | -13.762 | 0.6192 | 1.60602 / 57.44 | element 5, asphere |
| 12 | 16.681 | 0.2641 | air |  |
| 13 | 39.29 | 1.72 | 1.84666 / 23.78 | element 6 |
| 14 | -20.706 | d14 | air |  |
| 15 | infinity | 1.548 | air | stop |
| 16 | 8.322 | 1.72 | 1.8061 / 40.73 | element 7 |
| 17 | 117.23 | 2.121 | air |  |
| 18 | 9.757 | 1.72 | 1.66547 / 55.18 | element 8, asphere |
| 19 | -11.523 | 0.516 | 1.80518 / 25.46 | element 9 |
| 20 | 6.08 | d20 | air |  |
| 21 | 9.946 | 1.462 | 1.51443 / 63.28 | element 10, asphere |
| 22 | 26.945 | d22 | air |  |
| 23 | 12.405 | 1.978 | 1.6968 / 55.48 | element 11 |
| 24 | -12.405 | 0.516 | 1.7552 / 27.52 | element 12 |
| 25 | -23.164 | 0.43 | air |  |
| 26 | infinity | 0.774 | 1.5168 / 64.2 |  |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | -1.6874 | 3.3858E-04 | 2.177E-06 | 2.36E-07 | -6.3699E-09 |
| 18 | 0 | -4.0324E-04 | -3.0211E-06 | -7.9683E-07 | 2.6957E-08 |
| 21 | -0.66488 | -8.4504E-06 | 6.5101E-07 | 6.6053E-09 | -1.0698E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.92 | mm | 0.0197 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 15.29 | mm | 0.0612 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 47.23 | mm | 0.189 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  stop.
