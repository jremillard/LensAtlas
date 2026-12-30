# Zoom lens, 8 elements, 6.75 to 32.87 mm, f/3 to 4.94

- lens: US7764439B2/lens-table-3
- source: US7764439B2
- example: Lens table 3, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 6.75 to 32.87
- f_number: 3 to 4.94
- half_field_deg: 33.075 to 6.57
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens system and image pickup apparatus
using the same". It has 8 elements and 8 aspheric surfaces. The focal length is 6.75 to 32.87 mm at
f/3 to 4.94, with a half field of 33.075 to 6.57 degrees. The table gives 5 positions.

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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d8 | d14 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 6.75 | 3 | 33.075 | 1.1 | 9.88 | 2.3 | 6.35 |
| 2 | 10.1 | 3.21 | 20.795 | 3.63 | 7.01 | 2.03 | 7.66 |
| 3 | 14.89 | 3.42 | 13.95 | 6.06 | 5.07 | 3.5 | 7.5 |
| 4 | 22.16 | 3.92 | 9.53 | 6.96 | 2.15 | 4.4 | 9.5 |
| 5 | 32.87 | 4.94 | 6.57 | 7.77 | 0.9 | 13.69 | 6.11 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -207.236 | 0.8 | 2.00069 / 25.46 | element 1 |
| 2 | 26.58 | 0.2 | air |  |
| 3 | 12.563 | 4 | 1.7432 / 49.34 | element 2, asphere |
| 4 | -22.139 | d4 | air | asphere |
| 5 | -10.191 | 0.9 | 1.7725 / 49.6 | element 3, asphere |
| 6 | 4.658 | 1.07 | air | asphere |
| 7 | 7.375 | 1.7 | 1.92286 / 18.9 | element 4 |
| 8 | 15.578 | d8 | air |  |
| 9 | infinity | 0.1 | air | stop |
| 10 | 4.901 | 2.5 | 1.72916 / 54.68 | element 5 |
| 11 | -16.435 | 0.7 | 1.84666 / 23.78 | element 6 |
| 12 | 18.98 | 0.57 | air | asphere |
| 13 | 18.09 | 1 | 1.84666 / 23.78 | element 7 |
| 14 | 13.407 | d14 | air | asphere |
| 15 | 82.9 | 1.9 | 1.73077 / 40.51 | element 8, asphere |
| 16 | -29.635 | d16 | air | asphere |
| 17 | infinity | 0.5 | 1.54771 / 62.84 |  |
| 18 | infinity | 0.5 | air |  |
| 19 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 20 | infinity | 0.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0.021 | -1.64953E-06 | -2.18106E-06 | 3.97851E-08 | -2.74721E-10 | 0 |
| 4 | -9.819 | 3.43636E-05 | -2.17278E-06 | 5.80156E-08 | -4.92448E-10 | 0 |
| 5 | -12.89 | -1.33301E-04 | -3.88146E-05 | 5.02008E-06 | -2.50613E-07 | 4.52217E-09 |
| 6 | -2.045 | 2.73519E-03 | -1.56414E-04 | 1.52452E-05 | -9.82184E-07 | 2.57069E-08 |
| 12 | -53.993 | 1.0205E-03 | -1.34485E-04 | 9.98105E-06 | 2.87707E-08 | 0 |
| 14 | 0 | 2.43305E-03 | 1.83327E-04 | 8.10775E-06 | 0 | 0 |
| 15 | -2810.3 | -2.09125E-04 | -4.66061E-05 | 2.11256E-06 | -1.51596E-07 | 0 |
| 16 | 7.021 | -6.20436E-04 | -2.26702E-06 | -1.11042E-06 | -1.01627E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.75 | mm | 0.027 | printed | lens table of Lens table 3 in text.md |
| f_2 | focal length | position 2 | 10.1 | mm | 0.0404 | printed | lens table of Lens table 3 in text.md |
| f_3 | focal length | position 3 | 14.89 | mm | 0.0596 | printed | lens table of Lens table 3 in text.md |
| f_4 | focal length | position 4 | 22.16 | mm | 0.0886 | printed | lens table of Lens table 3 in text.md |
| f_5 | focal length | position 5 | 32.87 | mm | 0.131 | printed | lens table of Lens table 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.6 | mm | 0.03 | printed | lens table of Lens table 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.6 | mm | 0.03 | printed | lens table of Lens table 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.6 | mm | 0.03 | printed | lens table of Lens table 3 in text.md |
| bf_4 | paraxial focus from the last surface of the table | position 4 | 0.6 | mm | 0.03 | printed | lens table of Lens table 3 in text.md |
| bf_5 | paraxial focus from the last surface of the table | position 5 | 0.6 | mm | 0.03 | printed | lens table of Lens table 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The positions were added in the second check: the printed focal length follows from the spaces at
  each of them.
