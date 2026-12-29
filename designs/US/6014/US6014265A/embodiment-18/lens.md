# Zoom lens, 6 elements, 39.15 to 116.43 mm, f/4.64 to 10.82

- lens: US6014265A/embodiment-18
- source: US6014265A
- example: Embodiment 18, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.15 to 116.43
- f_number: 4.64 to 10.82
- half_field_deg: 28.5 to 10.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom optical system". It has 6 elements
and 2 aspheric surfaces. The focal length is 39.15 to 116.43 mm at f/4.64 to 10.82, with a half
field of 28.5 to 10.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d7 | d11 | d13 |
|---|---|---|---|---|---|---|---|
| 1 | 39.15 | 4.64 | 28.5 | 2 | 3.043 | 14.952 | 9.737 |
| 2 | 67.51 | 7.08 | 17.5 | 5.221 | 6.685 | 7.063 | 31.744 |
| 3 | 116.43 | 10.82 | 10.5 | 9.837 | 9.003 | 2 | 68.918 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -44.376 | 1.8 | 1.78472 / 25.68 | element 1 |
| 2 | -1897.3346 | 0.15 | air |  |
| 3 | 22.6448 | 2.3 | 1.51823 / 58.9 | element 2 |
| 4 | 128.221 | d4 | air |  |
| 5 | 25.7558 | 2.1 | 1.6727 / 32.1 | element 3 |
| 6 | 109.3944 | 1.5 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | -15.5145 | 1.6 | 1.78472 / 25.68 | element 4 |
| 9 | -23.2694 | 3.2938 | air |  |
| 10 | 156.633 | 3.8 | 1.52542 / 55.78 | element 5 |
| 11 | -17.051 | d11 | air | asphere |
| 12 | -14.7576 | 1.9 | 1.52542 / 55.78 | element 6, asphere |
| 13 | 98.3688 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 11 | -0.4536 | 2.5263E-07 | -5.2903E-11 | 1.2826E-11 |
| 12 | -2.1783 | 1.4896E-07 | 1.512E-09 | 3.5627E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.15 | mm | 0.157 | printed | lens table of Embodiment 18 in text.md |
| f_2 | focal length | position 2 | 67.51 | mm | 0.27 | printed | lens table of Embodiment 18 in text.md |
| f_3 | focal length | position 3 | 116.43 | mm | 0.466 | printed | lens table of Embodiment 18 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
