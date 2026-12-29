# Zoom lens, 8 elements, 4.8 to 14.4 mm, f/2.8 to 4.32

- lens: US5798872A/embodiment-4
- source: US5798872A
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.8 to 14.4
- f_number: 2.8 to 4.32
- half_field_deg: 35.1 to 12.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 8 elements and 2
aspheric surfaces. The focal length is 4.8 to 14.4 mm at f/2.8 to 4.32, with a half field of 35.1 to
12.3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d2 | d7 | d10 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 4.8 | 2.8 | 35.1 | 1.66003 | 12.91317 | 7.79779 | 1.01693 |
| 2 | 8.31 | 3.15 | 20.8 | 9.1296 | 5.44359 | 5.56715 | 3.24758 |
| 3 | 14.4 | 4.32 | 12.3 | 12.57108 | 2.00212 | 1.5 | 7.31473 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.2822 | 3 | 1.51633 / 64.15 | element 1 |
| 2 | 1315.9478 | d2 | air |  |
| 3 | 31.8864 | 1 | 1.7725 / 49.6 | element 2 |
| 4 | 5.643 | 3.7918 | air |  |
| 5 | -28.1638 | 1 | 1.48749 / 70.21 | element 3 |
| 6 | 21.7561 | 2.4 | 1.80518 / 25.43 | element 4 |
| 7 | -200 | d7 | air | asphere |
| 8 | infinity | 1 | air | stop |
| 9 | 17.1706 | 1.3 | 1.51633 / 64.15 | element 5 |
| 10 | 17.847 | d10 | air |  |
| 11 | 7.2818 | 3.7104 | 1.6779 / 55.33 | element 6, asphere |
| 12 | -56.4418 | 0.1319 | air |  |
| 13 | 23.3804 | 1 | 1.84666 / 23.78 | element 7 |
| 14 | 6.5725 | 0.8668 | air |  |
| 15 | 21.4669 | 2.2 | 1.7725 / 49.6 | element 8 |
| 16 | -20.1029 | d16 | air |  |
| 17 | infinity | 4 | 1.51633 / 64.15 |  |
| 18 | infinity | 1 | air |  |
| 19 | infinity | 2.1 | 1.51633 / 64.15 |  |
| 20 | infinity | 4.22 | 1.617 / 62.8 |  |
| 21 | infinity | 1 | air |  |
| 22 | infinity | 0.8 | 1.51633 / 64.15 |  |
| 23 | infinity | 1.1993 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 7 | 0 | -1.7097E-04 | -2.4272E-06 | -4.2782E-08 |
| 11 | 0 | -3.3609E-04 | -9.5814E-07 | -7.9857E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.8 | mm | 0.051 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 8.31 | mm | 0.0332 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 14.4 | mm | 0.0576 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
