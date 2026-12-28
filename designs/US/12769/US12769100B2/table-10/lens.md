# Zoom lens, 19 elements, 41.248 to 485.008 mm, f/4.61 to 8.2

- lens: US12769100B2/table-10
- source: US12769100B2
- example: Table 10, TABLE-US-00010 in text.md
- type: zoom lens
- elements: 19
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 41.248 to 485.008
- f_number: 4.61 to 8.2
- half_field_deg: 18.97 to 1.64
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by TAMRON CO., LTD. from the patent "Zoom lens and imaging device". It has 19 elements
and 2 aspheric surfaces. The focal length is 41.248 to 485.008 mm at f/4.61 to 8.2, with a half
field of 18.97 to 1.64 degrees. The table gives 3 positions.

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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d13 | d22 | d27 | d29 | d32 | d34 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 41.248 | 4.605 | 18.966 | 1 | 29.346 | 10.948 | 12.626 | 7.978 | 7.248 | 13.492 |
| 2 | 141.384 | 6.501 | 5.541 | 49.824 | 13.49 | 2.48 | 14.231 | 6.373 | 6.348 | 26.39 |
| 3 | 485.008 | 8.2 | 1.64 | 73.207 | 1.5 | 10.51 | 1.128 | 19.476 | 3.038 | 53.786 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 123.084 | 1.2 | 1.8707 / 40.73 | element 1 |
| 2 | 62.86 | 8.867 | 1.437 / 95.1 | element 2 |
| 3 | -1888.659 | 0.2 | air |  |
| 4 | 62.147 | 8.65 | 1.497 / 81.61 | element 3 |
| 5 | 2547.487 | d5 | air |  |
| 6 | 27.364 | 0.8 | 1.83481 / 42.72 | element 4 |
| 7 | 16.044 | 4.65 | air |  |
| 8 | -48.004 | 0.8 | 1.72916 / 54.67 | element 5 |
| 9 | 94.714 | 0.202 | air |  |
| 10 | 25.688 | 3.423 | 1.85451 / 25.15 | element 6 |
| 11 | -380.211 | 5.641 | air |  |
| 12 | -30.83 | 1 | 1.8042 / 46.5 | element 7 |
| 13 | 147.357 | d13 | air |  |
| 14 | infinity | 1.5 | air | stop |
| 15 | 66.258 | 2.168 | 1.8061 / 40.73 | element 8 |
| 16 | -357.546 | 0.201 | air |  |
| 17 | 83.859 | 3.529 | 1.69895 / 30.05 | element 9 |
| 18 | -26.655 | 0.8 | 2.001 / 29.13 | element 10 |
| 19 | 290.007 | 0.506 | air |  |
| 20 | 39.524 | 1 | 1.8707 / 40.73 | element 11 |
| 21 | 23.677 | 4 | 1.497 / 81.61 | element 12 |
| 22 | -84.948 | d22 | air |  |
| 23 | 39.371 | 3.298 | 1.59201 / 67.02 | element 13, asphere |
| 24 | -33.102 | 0.7 | air | asphere |
| 25 | -72.9 | 0.8 | 2.001 / 29.13 | element 14 |
| 26 | 40.966 | 2.746 | 1.62004 / 36.3 | element 15 |
| 27 | -54.85 | d27 | air |  |
| 28 | 60.904 | 0.8 | 1.59282 / 68.62 | element 16 |
| 29 | 22.079 | d29 | air |  |
| 30 | -76.129 | 0.8 | 1.72916 / 54.67 | element 17 |
| 31 | 19.496 | 4.783 | 1.6727 / 32.17 | element 18 |
| 32 | -28.648 | d32 | air |  |
| 33 | -28.495 | 0.8 | 1.8707 / 40.73 | element 19 |
| 34 | -4654.016 | d34 | air |  |
| 35 | infinity | 2.5 | 1.5168 / 64.2 |  |
| 36 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 23 | 0 | -3.52424E-06 | -3.64066E-08 | 2.39624E-09 | -4.05257E-11 | 2.85205E-13 |
| 24 | 0 | 1.26778E-05 | -1.01983E-08 | 1.40512E-09 | -2.9057E-11 | 2.37507E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 41.248 | mm | 0.165 | printed | TABLE-US-00010 or the text next to it |
| f_2 | focal length | position 2 | 141.384 | mm | 0.566 | printed | TABLE-US-00010 or the text next to it |
| f_3 | focal length | position 3 | 485.008 | mm | 1.94 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
