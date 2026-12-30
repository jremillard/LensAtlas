# Zoom lens, 6 elements, 5.04 to 23.95 mm, f/3.64 to 6.44

- lens: US8547646B2/table-2
- source: US8547646B2
- example: TABLE-US-00002 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.04 to 23.95
- f_number: 3.64 to 6.44
- half_field_deg: 37.54 to 9.19
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Samsung Electronics Co., Ltd. from the patent "Compact zoom lens". It has 6 elements
and 6 aspheric surfaces. The focal length is 5.04 to 23.95 mm at f/3.64 to 6.44, with a half field
of 37.54 to 9.19 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 |
|---|---|---|---|---|---|---|
| 1 | 5.04 | 3.64 | 37.54 | 18.2761 | 4.6801 | 2.2637 |
| 2 | 11.09 | 5.52 | 19.25 | 6.165 | 9.8188 | 2.1361 |
| 3 | 23.95 | 6.44 | 9.19 | 0.61 | 20.3133 | 2.4348 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 413.40668 | 0.5 | 1.890397 / 35.2249 | element 1 |
| 2 | 7.33036 | 1.510654 | air |  |
| 3 | 10.35433 | 1.60611 | 2.0988 / 16.753 | element 2, asphere |
| 4 | 16.26243 | d4 | air | asphere |
| 5 | 5.51674 | 1.428697 | 1.589130 / 61.2 | element 3, asphere |
| 6 | -30.79599 | 0.1 | air | asphere |
| 7 | 7.50894 | 1.538652 | 1.836069 / 44.0131 | element 4 |
| 8 | -8.61441 | 0.4 | 1.671977 / 31.4769 | element 5 |
| 9 | 3.26451 | 0.7 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | -46.52710 | 1.415888 | 1.531200 / 56.51 | element 6, asphere |
| 12 | -9.82793 | d12 | air | asphere |
| 13 | infinity | 0.3 | 1.516798 / 64.1983 | prism, filter or cover glass |
| 14 | infinity | 0.3 | air |  |
| 15 | infinity | 0.5 | 1.516798 / 64.1983 | prism, filter or cover glass |
| 16 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -1 | -1.90605E-04 | -4.74056E-06 | 2.43496E-07 | -3.13685E-09 |
| 4 | -1 | -4.02146E-04 | -3.82411E-06 | 2.77395E-07 | -5.62687E-09 |
| 5 | -3.62708 | 1.79689E-03 | -7.87258E-05 | 2.63601E-06 | -1.6808E-07 |
| 6 | -1 | 2.86809E-04 | -4.88853E-06 | 3.46043E-07 | -1.37397E-07 |
| 11 | -1 | -4.7294E-04 | -6.05292E-06 | 2.8562E-06 | -8.36964E-09 |
| 12 | -1 | -4.36722E-04 | -3.96137E-06 | 1.69117E-06 | 4.64891E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.04 | mm | 0.0202 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.5 | mm | 0.006 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 11.09 | mm | 0.0444 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.5 | mm | 0.006 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 23.95 | mm | 0.0958 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.5 | mm | 0.012 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table at every position and real rays on the axis meet at the image
  plane.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, 5, 6,
  7, 8, 9, none, 11, 12, 13, 14, 15, 16.
- The printed angle is the full field; half of it is given here.
