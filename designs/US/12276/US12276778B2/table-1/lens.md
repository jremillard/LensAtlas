# Zoom lens, 15 elements, 16.483 to 27.168 mm, f/2.91

- lens: US12276778B2/table-1
- source: US12276778B2
- example: Table 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.483 to 27.168
- f_number: 2.91
- half_field_deg: 54.1 to 37.15
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by TAMRON CO., LTD. from the patent "Zoom lens and imaging device". It has 15 elements
and 6 aspheric surfaces. The focal length is 16.483 to 27.168 mm at f/2.91, with a half field of
54.1 to 37.15 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 14 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d14 | d16 | d21 | d23 | d29 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 16.483 | 2.91 | 54.102 | 18.75 | 1.811 | 4.015 | 2.001 | 3.679 | 13.855 |
| 2 | 21.154 | 2.91 | 45.177 | 9.409 | 3.62 | 2.206 | 2.699 | 3.976 | 17.311 |
| 3 | 27.168 | 2.91 | 37.149 | 1 | 4.826 | 1 | 3.872 | 3.738 | 21.54 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 75.315 | 1.5 | 1.8707 / 40.73 | element 1 |
| 2 | 18.685 | 4.046 | air |  |
| 3 | 28.684 | 1.2 | 1.6935 / 53.2 | element 2, asphere |
| 4 | 15.681 | 10.357 | air | asphere |
| 5 | -39.95 | 0.8 | 1.59282 / 68.62 | element 3 |
| 6 | 106.311 | 0.2 | air |  |
| 7 | 54.017 | 5.621 | 1.77047 / 29.74 | element 4 |
| 8 | -60.895 | d8 | air |  |
| 9 | 31.304 | 3.538 | 1.73037 / 32.23 | element 5 |
| 10 | -143.039 | 7.158 | air |  |
| 11 | 68.546 | 3.181 | 1.437 / 95.1 | element 6 |
| 12 | -36.989 | 0.8 | 2.00069 / 25.46 | element 7 |
| 13 | 438.443 | 1.095 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | -30.169 | 0.8 | 1.91082 / 35.25 | element 8 |
| 16 | -74.267 | d16 | air |  |
| 17 | 17.654 | 1 | 2.001 / 29.13 | element 9 |
| 18 | 12.807 | 7.058 | 1.497 / 81.61 | element 10 |
| 19 | -41.211 | 0.2 | air |  |
| 20 | 28.448 | 4.182 | 1.59201 / 67.02 | element 11, asphere |
| 21 | -49.212 | d21 | air | asphere |
| 22 | -125.116 | 0.8 | 1.91082 / 35.25 | element 12 |
| 23 | 27.205 | d23 | air |  |
| 24 | 43.396 | 6.574 | 1.92286 / 20.88 | element 13 |
| 25 | -26.648 | 0.2 | air |  |
| 26 | -48.78 | 0.8 | 2.00069 / 25.46 | element 14 |
| 27 | 55.282 | 3.812 | air |  |
| 28 | -68.449 | 1.251 | 1.85135 / 40.1 | element 15, asphere |
| 29 | 1315.39 | d29 | air | asphere |
| 30 | infinity | 2.5 | 1.5168 / 64.2 |  |
| 31 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -3.51116 | 3.95184E-05 | -1.04764E-07 | 2.03466E-10 | 3.86021E-14 | -8.90845E-16 |
| 4 | -0.254287 | 4.4604E-06 | -1.21409E-07 | -2.84872E-10 | 1.81562E-12 | -6.56251E-15 |
| 20 | 0 | -1.85267E-05 | -3.35761E-08 | -5.84711E-10 | -6.62524E-13 | -6.09434E-15 |
| 21 | 0 | 1.96468E-05 | -4.87985E-08 | -1.40021E-09 | 7.26759E-12 | -4.33117E-14 |
| 28 | 0 | -1.82953E-04 | 9.32881E-07 | -7.67804E-09 | 3.65908E-11 | -1.24204E-13 |
| 29 | 0 | -1.40663E-04 | 9.88945E-07 | -5.42555E-09 | 1.99451E-11 | -3.31357E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.483 | mm | 0.0659 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 21.154 | mm | 0.0846 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 27.168 | mm | 0.109 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
