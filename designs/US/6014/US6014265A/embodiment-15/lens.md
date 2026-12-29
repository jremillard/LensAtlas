# Zoom lens, 6 elements, 39.14 to 116.4 mm, f/4.64 to 10.82

- lens: US6014265A/embodiment-15
- source: US6014265A
- example: Embodiment 15, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.14 to 116.4
- f_number: 4.64 to 10.82
- half_field_deg: 28.2 to 10.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom optical system". It has 6 elements
and 2 aspheric surfaces. The focal length is 39.14 to 116.4 mm at f/4.64 to 10.82, with a half field
of 28.2 to 10.5 degrees. The table gives 3 positions.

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
| 1 | 39.14 | 4.64 | 28.2 | 0.6 | 3.234 | 16.16 | 9.668 |
| 2 | 67.5 | 7.08 | 17.5 | 3.43 | 7.523 | 8.118 | 31.629 |
| 3 | 116.4 | 10.82 | 10.5 | 8.885 | 10.641 | 2.8 | 68.273 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -43.8601 | 1.8 | 1.78472 / 25.68 | element 1 |
| 2 | -1030.7853 | 0.15 | air |  |
| 3 | 24.1803 | 2.5 | 1.51823 / 58.9 | element 2 |
| 4 | 139.6404 | d4 | air |  |
| 5 | 29.5852 | 2.3 | 1.6727 / 32.1 | element 3 |
| 6 | 206.6298 | 0.7 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | -15.7528 | 1.6 | 1.78472 / 25.68 | element 4 |
| 9 | -23.7259 | 3.4834 | air |  |
| 10 | 221.9716 | 4 | 1.52542 / 55.78 | element 5 |
| 11 | -16.3581 | d11 | air | asphere |
| 12 | -15.0483 | 1.9 | 1.52542 / 55.78 | element 6, asphere |
| 13 | 96.7496 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 11 | -0.444 | 4.1778E-07 | 3.9989E-09 | 4.8052E-11 |
| 12 | -2.1777 | 2.7425E-07 | -3.7741E-09 | 1.1455E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.14 | mm | 0.157 | printed | lens table of Embodiment 15 in text.md |
| f_2 | focal length | position 2 | 67.5 | mm | 0.27 | printed | lens table of Embodiment 15 in text.md |
| f_3 | focal length | position 3 | 116.4 | mm | 0.466 | printed | lens table of Embodiment 15 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
