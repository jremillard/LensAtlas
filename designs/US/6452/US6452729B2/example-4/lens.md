# Zoom lens, 10 elements, 5 to 15 mm, f/2.79 to 3.08

- lens: US6452729B2/example-4
- source: US6452729B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5 to 15
- f_number: 2.79 to 3.08
- half_field_deg: 35.05 to 12.55
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd from the patent "Taking lens device". It has 10 elements and 5
aspheric surfaces. The focal length is 5 to 15 mm at f/2.79 to 3.08, with a half field of 35.05 to
12.55 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d17 | d21 |
|---|---|---|---|---|---|---|
| 1 | 5 | 2.79 | 35.05 | 12.36 | 0.891 | 1.201876 |
| 2 | 9.5 | 2.93 | 19.55 | 4.146 | 6.019 | 1.204571 |
| 3 | 15 | 3.08 | 12.55 | 0.8 | 12.287 | 1.208404 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.015 | 0.8 | 1.85 / 40.04 | element 1 |
| 2 | 5.379 | 3 | air |  |
| 3 | -16.773 | 0.8 | 1.522 / 52.2 | element 2, asphere |
| 4 | 22.729 | 0.8 | air | asphere |
| 5 | 13.773 | 1.5 | 1.84666 / 23.82 | element 3 |
| 6 | 92.478 | d6 | air |  |
| 7 | infinity | 0.6 | air | stop |
| 8 | 12.752 | 2.183 | 1.7545 / 51.57 | element 4 |
| 9 | -40.474 | 0.1 | air |  |
| 10 | 5.681 | 2.991 | 1.651 / 55.78 | element 5 |
| 11 | -64.723 | 0.01 | 1.514 / 42.83 | element 6 |
| 12 | -64.723 | 0.735 | 1.84666 / 23.82 | element 7 |
| 13 | 6.146 | 1.351 | air |  |
| 14 | -8.613 | 1.5 | 1.5834 / 30.23 | element 8, asphere |
| 15 | -5.19 | 1.15 | air | asphere |
| 16 | -5.61 | 1 | 1.84666 / 23.82 | element 9 |
| 17 | -11.463 | d17 | air | asphere |
| 18 | 14.286 | 1.8 | 1.7433 / 49.22 | element 10 |
| 19 | -39.143 | 0.729 | air |  |
| 20 | infinity | 2 | 1.5168 / 64.2 |  |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | 1.4896E-03 | -7.7366E-05 | 2.2258E-06 |
| 4 | 0 | 1.0851E-03 | -7.2877E-05 | 1.7235E-06 |
| 14 | 0 | 4.9687E-04 | 3.7785E-04 | -1.2728E-05 |
| 15 | 0 | 3.6388E-03 | 3.1081E-04 | 3.328E-06 |
| 17 | 0 | -9.6914E-04 | 5.7013E-06 | 3.2987E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5 | mm | 0.051 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 9.5 | mm | 0.051 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 15 | mm | 0.06 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
