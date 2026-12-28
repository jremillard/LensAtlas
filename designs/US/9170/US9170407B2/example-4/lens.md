# Zoom lens, 9 elements, 4.56 to 52.65 mm, f/3.6 to 7.19

- lens: US9170407B2/example-4
- source: US9170407B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.56 to 52.65
- f_number: 3.6 to 7.19
- half_field_deg: 34.57 to 4.21
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 9 elements and 5 aspheric surfaces. The focal length is 4.56 to 52.65 mm
at f/3.6 to 7.19, with a half field of 34.57 to 4.21 degrees. The table gives 3 positions.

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
| 1 | 4.56 | 3.6 | 34.57 | 0.33 | 15.38 | 3.66 | 2.64 |
| 2 | 24.81 | 5.34 | 8.88 | 11.63 | 2.92 | 5.91 | 7.64 |
| 3 | 52.65 | 7.19 | 4.21 | 14.83 | 0.55 | 16.87 | 3.2 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.294 | 0.65 | 1.94595 / 18 | element 1 |
| 2 | 14.192 | 3.56 | 1.58913 / 61.3 | element 2 |
| 3 | -125.103 | d3 | air | asphere |
| 4 | -57.27 | 0.5 | 1.88202 / 37.2 | element 3, asphere |
| 5 | 6.068 | 2.44 | air | asphere |
| 6 | -33 | 0.3 | 1.7725 / 49.6 | element 4 |
| 7 | 16.427 | 0.05 | air |  |
| 8 | 9.373 | 1.48 | 1.95906 / 17.5 | element 5 |
| 9 | 30.494 | d9 | air |  |
| 10 | infinity | -0.2 | air | stop |
| 11 | 4.766 | 1.45 | 1.59201 / 67 | element 6, asphere |
| 12 | -13.58 | 0.1 | air | asphere |
| 13 | 3.878 | 1.16 | 1.57501 / 41.5 | element 7 |
| 14 | 23.811 | 0.3 | 2.001 / 29.1 | element 8 |
| 15 | 3.083 | 1.34 | air |  |
| 16 | infinity | d16 | air |  |
| 17 | 10.371 | 1.67 | 1.60311 / 60.6 | element 9 |
| 18 | 57.626 | d18 | air |  |
| 19 | infinity | 0.8 | 1.51633 / 64.1 |  |
| 20 | infinity | 1.04 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 28.225 | 1.60727E-05 | -3.00104E-08 | 1.51936E-10 |
| 4 | -241.681 | 1.87013E-04 | -4.1091E-06 | 2.21492E-08 |
| 5 | -0.669692 | 8.56979E-04 | 2.1172E-05 | 2.71143E-07 |
| 11 | -0.795081 | -9.34084E-05 | -1.16738E-05 | 0 |
| 12 | -14.7464 | -3.54316E-04 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.56 | mm | 0.0182 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 4.21 | mm | 0.0168 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 24.81 | mm | 0.0992 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 9.21 | mm | 0.0368 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 52.65 | mm | 0.211 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 4.77 | mm | 0.0263 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful values** `bf_1` (calculated 4.23149), `bf_2` (calculated 9.2527), `bf_3` (calculated
  4.84355): printed BF is the table's own distance to the image (spaces plus filter t/n), not
  exactly the paraxial focus.
