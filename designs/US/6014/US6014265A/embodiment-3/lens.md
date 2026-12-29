# Zoom lens, 6 elements, 30.5 to 87 mm, f/4.69 to 10.36

- lens: US6014265A/embodiment-3
- source: US6014265A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 30.5 to 87
- f_number: 4.69 to 10.36
- half_field_deg: 29.8 to 11.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom optical system". It has 6 elements
and 3 aspheric surfaces. The focal length is 30.5 to 87 mm at f/4.69 to 10.36, with a half field of
29.8 to 11.4 degrees. The table gives 3 positions.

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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d7 | d11 | d13 |
|---|---|---|---|---|---|---|---|
| 1 | 30.5 | 4.69 | 29.8 | 1.779 | 3.459 | 11.602 | 6.999 |
| 2 | 50 | 7.06 | 19.1 | 7.191 | 1.892 | 6.098 | 23.224 |
| 3 | 87 | 10.36 | 11.4 | 16.524 | 5.052 | 1.053 | 44.07 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -32.463 | 2 | 1.76182 / 26.52 | element 1 |
| 2 | -59.59 | 0.1 | air |  |
| 3 | 18.025 | 3.096 | 1.60311 / 60.64 | element 2 |
| 4 | 56.28 | d4 | air |  |
| 5 | -22.857 | 4.075 | 1.52542 / 55.78 | element 3, asphere |
| 6 | -16.117 | 0.2 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | 60.548 | 2.803 | 1.84666 / 23.78 | element 4 |
| 9 | 36.519 | 1.201 | air |  |
| 10 | -1796.395 | 2.79 | 1.51633 / 64.14 | element 5 |
| 11 | -14.086 | d11 | air | asphere |
| 12 | -12.913 | 1.5 | 1.48749 / 70.23 | element 6, asphere |
| 13 | 46.171 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -1.18339E-04 | -9.04268E-07 | 3.98631E-08 | 0 |
| 11 | 0 | 5.31821E-05 | -3.78901E-07 | 1.47543E-08 | 0 |
| 12 | -0.548 | 1.11357E-04 | 5.01932E-07 | -1.00759E-08 | 4.60521E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 30.5 | mm | 0.122 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 87 | mm | 0.348 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
