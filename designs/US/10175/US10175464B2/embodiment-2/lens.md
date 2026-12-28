# Zoom lens, 10 elements, 15.45 to 44.45 mm, f/3.6 to 6.44

- lens: US10175464B2/embodiment-2
- source: US10175464B2
- example: Numerical Embodiment 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 15.45 to 44.45
- f_number: 3.6 to 6.44
- half_field_deg: 41.48 to 17.08
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 10 elements and 6 aspheric surfaces. The focal length is 15.45 to 44.45
mm at f/3.6 to 6.44, with a half field of 41.48 to 17.08 degrees. The table gives 3 positions.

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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d14 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 15.45 | 3.6 | 41.48 | 24.69 | 1.5 | 6.83 | 3.81 |
| 2 | 30 | 5 | 24.48 | 6.95 | 2.88 | 5.45 | 16.28 |
| 3 | 44.45 | 6.44 | 17.08 | 1 | 3.64 | 4.7 | 28.81 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 44.088 | 1.5 | 1.804 / 46.6 | element 1 |
| 2 | 12.024 | 7.25 | air |  |
| 3 | 305.869 | 2.16 | 1.52996 / 55.8 | element 2, asphere |
| 4 | 60.539 | 0.2 | air | asphere |
| 5 | 44.129 | 1.95 | 1.92286 / 20.9 | element 3 |
| 6 | 124.704 | d6 | air |  |
| 7 | 177.683 | 1.41 | 1.48749 / 70.2 | element 4 |
| 8 | -58.229 | 1 | air |  |
| 9 | 13.551 | 3.21 | 1.7725 / 49.6 | element 5 |
| 10 | -58.777 | 0.93 | 1.85478 / 24.8 | element 6 |
| 11 | 42.811 | 1 | air |  |
| 12 | infinity | 2.4 | air | stop |
| 13 | -42.45 | 1.59 | 1.58313 / 59.4 | element 7, asphere |
| 14 | -16.814 | d14 | air | asphere |
| 15 | 40.26 | 0.7 | 2.001 / 29.1 | element 8 |
| 16 | 17.774 | d16 | air |  |
| 17 | -21.539 | 1.3 | 1.58313 / 59.4 | element 9, asphere |
| 18 | -46.946 | d18 | air | asphere |
| 19 | -86.066 | 4 | 1.62041 / 60.3 | element 10 |
| 20 | -26.339 | 0.2 | air |  |
| 21 | infinity | 11.36 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | -2.97429E-05 | -3.81377E-07 | 8.19005E-09 | -4.63624E-11 | -2.32074E-14 |
| 4 | 0 | -6.53077E-05 | -4.60881E-07 | 1.0077E-08 | -8.77115E-11 | 1.58853E-13 |
| 13 | 0 | -1.59675E-04 | 1.60226E-06 | 1.00496E-07 | -6.92626E-10 | 0 |
| 14 | 0 | 1.74475E-05 | 2.77834E-06 | 3.74502E-08 | 4.48867E-10 | 0 |
| 17 | 0 | 3.23554E-04 | 2.71515E-06 | -5.02802E-07 | 1.32229E-08 | -1.31432E-10 |
| 18 | 0 | 3.58547E-04 | 1.02352E-06 | -2.88766E-07 | 6.60305E-09 | -5.33924E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.45 | mm | 0.0618 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 11.36 | mm | 0.0454 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 30 | mm | 0.12 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 11.36 | mm | 0.0454 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 44.45 | mm | 0.178 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 11.36 | mm | 0.0454 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
