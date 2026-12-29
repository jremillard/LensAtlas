# Zoom lens, 7 elements, 7.73 to 19.64 mm, f/2.75 to 4.09

- lens: US5260834A/example-4
- source: US5260834A
- example: Example 4, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.73 to 19.64
- f_number: 2.75 to 4.09
- half_field_deg: 22.2 to 8.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Small zoom lens system". It has 7 elements
and 2 aspheric surfaces. The focal length is 7.73 to 19.64 mm at f/2.75 to 4.09, with a half field
of 22.2 to 8.8 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d6 | d7 | d13 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 7.73 | 2.75 | 22.2 | 0.763 | 9.097 | 5.427 | 0.5 | 0.999861 |
| 2 | 12.32 | 3.23 | 14.3 | 5.618 | 4.241 | 3.496 | 2.432 | 0.999748 |
| 3 | 19.64 | 4.09 | 8.8 | 9.06 | 0.8 | 0.7 | 5.227 | 0.999789 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.7093 | 0.9 | 1.84666 / 23.78 | element 1 |
| 2 | 12.9208 | 0.9036 | air |  |
| 3 | 201.1721 | 1.7955 | 1.6968 / 56.49 | element 2 |
| 4 | -39.5354 | d4 | air |  |
| 5 | -22.8157 | 0.7913 | 1.618 / 63.38 | element 3 |
| 6 | 15.5874 | d6 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | 5.1543 | 2.5022 | 1.6935 / 53.23 | element 4, asphere |
| 9 | -22.3031 | 0.9119 | air |  |
| 10 | 32.2246 | 0.7024 | 1.84666 / 23.78 | element 5 |
| 11 | 4.1669 | 0.6233 | air |  |
| 12 | 4.5536 | 1.4312 | 1.6935 / 53.23 | element 6, asphere |
| 13 | 5.234 | d13 | air |  |
| 14 | 8.9826 | 1.7462 | 1.69895 / 30.12 | element 7 |
| 15 | 369.4686 | 0.4813 | air |  |
| 16 | infinity | 1.2 | 1.51633 / 64.15 |  |
| 17 | infinity | 3.3 | 1.54771 / 62.83 |  |
| 18 | infinity | 0.375 | air |  |
| 19 | infinity | 0.45 | 1.51633 / 64.15 |  |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 8 | 0 | -6.5095E-04 | -1.6721E-05 | -1.1123E-06 |
| 12 | 0 | -9.4384E-04 | -1.0989E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.73 | mm | 0.0309 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 12.32 | mm | 0.0493 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 19.64 | mm | 0.0786 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
