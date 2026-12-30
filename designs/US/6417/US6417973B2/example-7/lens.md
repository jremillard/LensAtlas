# Zoom lens, 8 elements, 4.5 to 12.9 mm, f/2.684 to 4.489

- lens: US6417973B2/example-7
- source: US6417973B2
- example: Example 7, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.5 to 12.9
- f_number: 2.684 to 4.489
- half_field_deg: 31.9 to 12.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Electronic image pickup equipment". It has
8 elements and 2 aspheric surfaces. The focal length is 4.5 to 12.9 mm at f/2.684 to 4.489, with a
half field of 31.9 to 12.2 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d8 | d14 | d16 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 4.50001 | 2.6837 | 31.9 | 12.81554 | 2.4746 | 0.88665 | 1.206199 |
| 2 | 8.69997 | 3.5405 | 17.8 | 4.21755 | 6.9624 | 1.49525 | 1.207209 |
| 3 | 12.89995 | 4.4888 | 12.2 | 1.5 | 12.52366 | 1.37807 | 1.207112 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.0267 | 2.3 | 1.834 / 37.16 | element 1 |
| 2 | 61.6747 | 0.4 | air |  |
| 3 | 15.9771 | 0.7 | 1.8061 / 40.92 | element 2 |
| 4 | 5.5 | 3.2 | air |  |
| 5 | -71.2824 | 0.7 | 1.7725 / 49.6 | element 3 |
| 6 | 10.6103 | 0.5 | air |  |
| 7 | 8.4732 | 1.9 | 1.84666 / 23.78 | element 4 |
| 8 | 19.1024 | d8 | air |  |
| 9 | infinity | 1.2 | air | stop |
| 10 | 4.2893 | 2.5 | 1.8061 / 40.92 | element 5, asphere |
| 11 | infinity | 0.7 | 1.7847 / 26.29 | element 6 |
| 12 | 3.2649 | 0.8 | air |  |
| 13 | 6.1863 | 1.8 | 1.6935 / 53.21 | element 7, asphere |
| 14 | -176.5384 | d14 | air |  |
| 15 | 15.9331 | 2 | 1.48749 / 70.23 | element 8 |
| 16 | -27.9214 | d16 | air |  |
| 17 | infinity | 0.8 | 1.51633 / 64.14 |  |
| 18 | infinity | 1.5 | 1.54771 / 62.84 |  |
| 19 | infinity | 0.8 | air |  |
| 20 | infinity | 0.75 | 1.51633 / 64.14 |  |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | 0 | -3.6659E-04 | -4.1952E-05 | -1.6473E-07 |
| 13 | 0 | -4.839E-04 | -1.3717E-07 | 8.2327E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.50001 | mm | 0.018 | printed | lens table of Example 7 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.2 | mm | 0.051 | printed | lens table of Example 7 in text.md |
| f_2 | focal length | position 2 | 8.69997 | mm | 0.0348 | printed | lens table of Example 7 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.2 | mm | 0.051 | printed | lens table of Example 7 in text.md |
| f_3 | focal length | position 3 | 12.89995 | mm | 0.0516 | printed | lens table of Example 7 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1.2 | mm | 0.051 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
