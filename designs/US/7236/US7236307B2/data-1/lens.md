# Zoom lens, 9 elements, 6.16 to 23.24 mm, f/2.82 to 4.8

- lens: US7236307B2/data-1
- source: US7236307B2
- example: Numerical Data 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.16 to 23.24
- f_number: 2.82 to 4.8
- half_field_deg: 36.15 to 10.95
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom optical system and imaging apparatus using
the same". It has 9 elements and 3 aspheric surfaces. The focal length is 6.16 to 23.24 mm at f/2.82
to 4.8, with a half field of 36.15 to 10.95 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d9 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 6.16 | 2.82 | 36.15 | 1.2 | 11.39 | 2.54 | 3.63 |
| 2 | 11.33 | 3.39 | 21.5 | 5.57 | 3.59 | 6.98 | 5.37 |
| 3 | 23.24 | 4.8 | 10.95 | 15.12 | 1.5 | 21.05 | 2.87 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 35.33 | 1.5 | 1.84666 / 23.78 | element 1 |
| 2 | 25.79 | 4.46 | 1.6935 / 53.21 | element 2 |
| 3 | infinity | d3 | air |  |
| 4 | 285.07 | 1.2 | 1.7725 / 49.6 | element 3, asphere |
| 5 | 6.33 | 3.41 | air |  |
| 6 | 35.06 | 0.8 | 1.57135 / 52.95 | element 4 |
| 7 | 9.24 | 0.14 | air |  |
| 8 | 8.12 | 2.27 | 1.84666 / 23.78 | element 5 |
| 9 | 17.43 | d9 | air |  |
| 10 | infinity | 1 | air | stop |
| 11 | 7.41 | 3.12 | 1.883 / 40.76 | element 6 |
| 12 | -24.13 | 0.37 | air |  |
| 13 | -11.37 | 1 | 1.80518 / 25.42 | element 7 |
| 14 | 7.46 | 0.58 | air |  |
| 15 | 1039.49 | 1.81 | 1.6935 / 53.21 | element 8, asphere |
| 16 | -8.9 | d16 | air | asphere |
| 17 | 13.33 | 4.32 | 1.48749 / 70.23 | element 9 |
| 18 | -34.06 | d18 | air |  |
| 19 | infinity | 1.2 | 1.51633 / 64.14 |  |
| 20 | infinity | 1.56 | 1.54771 / 62.84 |  |
| 21 | infinity | 0.6 | air |  |
| 22 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 23 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | -150.2774 | 8.1548E-05 | -3.1435E-07 | 2.1764E-10 |
| 15 | 0 | -7.0627E-04 | -3.1089E-05 | 1.7763E-06 |
| 16 | 0.0839 | -3.1546E-04 | -3.1004E-05 | 1.1579E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.16 | mm | 0.0246 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 11.33 | mm | 0.0453 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 23.24 | mm | 0.093 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
