# Zoom lens, 17 elements, 12.3 to 34.5 mm, f/3.6 to 4.6

- lens: US7248416B2/table-7
- source: US7248416B2
- example: Table 7, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.3 to 34.5
- f_number: 3.6 to 4.6
- half_field_deg: 50.3 to 22.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PENTAX Corporation from the patent "Wide-angle zoom lens system". It has 17 elements
and 3 aspheric surfaces. The focal length is 12.3 to 34.5 mm at f/3.6 to 4.6, with a half field of
50.3 to 22.1 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d15 | d21 | d29 |
|---|---|---|---|---|---|---|---|
| 1 | 12.3 | 3.6 | 50.3 | 33.28 | 2.75 | 6.09 | 37.889503 |
| 2 | 20 | 4.1 | 35.2 | 14.13 | 5.97 | 5.2 | 46.915602 |
| 3 | 34.5 | 4.6 | 22.1 | 2.5 | 11.25 | 2.2 | 63.598854 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 117.127 | 2.1 | 1.7725 / 49.6 | element 1, asphere |
| 2 | 29.886 | 4.14 | air |  |
| 3 | 50.059 | 1.7 | 1.73126 / 53 | element 2 |
| 4 | 21.41 | 12.11 | air |  |
| 5 | -135.838 | 1.95 | 1.74534 / 53 | element 3 |
| 6 | 27.089 | 2.49 | air | asphere |
| 7 | 29.994 | 3.64 | 1.82555 / 24.6 | element 4 |
| 8 | 120.872 | d8 | air |  |
| 9 | infinity | 1.44 | air | stop in the patent, stop |
| 10 | 29.694 | 1 | 1.80518 / 25.4 | 9 in the patent, element 5 |
| 11 | 16.604 | 3.96 | 1.52367 / 49.8 | 10 in the patent, element 6 |
| 12 | -141.762 | 0.1 | air | 11 in the patent |
| 13 | 27.47 | 4.9 | 1.497 / 81.6 | 12 in the patent, element 7 |
| 14 | -18.337 | 1 | 1.8004 / 42.2 | 13 in the patent, element 8 |
| 15 | -29.306 | d15 | air | 14 in the patent |
| 16 | -44.364 | 2.53 | 1.84666 / 23.8 | 15 in the patent, element 9 |
| 17 | -13.71 | 1 | 1.81674 / 38 | 16 in the patent, element 10 |
| 18 | 438.367 | 0.93 | air | 17 in the patent |
| 19 | -34.805 | 1 | 1.804 / 46.6 | 18 in the patent, element 11 |
| 20 | 23.818 | 2.2 | 1.80518 / 25.4 | 19 in the patent, element 12 |
| 21 | -194.537 | d21 | air | 20 in the patent |
| 22 | 97.963 | 4.33 | 1.497 / 81.6 | 21 in the patent, element 13 |
| 23 | -17.216 | 0.1 | air | 22 in the patent |
| 24 | -53.058 | 5.03 | 1.48749 / 70.2 | 23 in the patent, element 14 |
| 25 | -12.949 | 1 | 1.80518 / 25.4 | 24 in the patent, element 15 |
| 26 | -41.506 | 0.1 | air | 25 in the patent |
| 27 | -292.968 | 0.1 | 1.52972 / 42.7 | 26 in the patent, element 16, asphere |
| 28 | -39.18 | 1.12 | 1.48749 / 70.2 | 27 in the patent, element 17 |
| 29 | -46.99 | d29 | air | 28 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.6314E-05 | -2.3372E-08 | 2.8111E-11 | -1.2557E-14 |
| 6 | 0 | 1.5008E-05 | -3.956E-08 | -4.4122E-11 | 4.2243E-13 |
| 27 | 0 | -1.2831E-05 | -1.8041E-08 | 1.4011E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.3 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 37.9 | mm | 0.152 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 20 | mm | 0.08 | printed | TABLE-US-00007 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 46.92 | mm | 0.188 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 34.5 | mm | 0.138 | printed | TABLE-US-00007 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 63.61 | mm | 0.254 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  number of surfaces.
