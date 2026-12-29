# Zoom lens, 7 elements, 32.33 to 121.25 mm, f/4.6 to 10.2

- lens: US6014265A/embodiment-19
- source: US6014265A
- example: Embodiment 19, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 32.33 to 121.25
- f_number: 4.6 to 10.2
- half_field_deg: 33 to 10
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom optical system". It has 7 elements
and 2 aspheric surfaces. The focal length is 32.33 to 121.25 mm at f/4.6 to 10.2, with a half field
of 33 to 10 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d6 | d7 | d11 | d14 |
|---|---|---|---|---|---|---|---|---|
| 1 | 32.33 | 4.6 | 33 | 1.206 | 2.03 | 3.029 | 13.201 | 6.177 |
| 2 | 62.05 | 6.85 | 18.8 | 9.792 | 3.506 | 5.933 | 6.475 | 26.818 |
| 3 | 121.25 | 10.2 | 10 | 18.51 | 6.878 | 7.283 | 1.723 | 63.812 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -39.6039 | 1.8754 | 1.84666 / 23.78 | element 1 |
| 2 | -276.2516 | 1.5832 | air |  |
| 3 | 109.0209 | 3.1462 | 1.48749 / 70.23 | element 2 |
| 4 | -36.6668 | d4 | air |  |
| 5 | 14.6902 | 2.1417 | 1.7552 / 27.51 | element 3 |
| 6 | 23.73 | d6 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | -13.9665 | 1.8384 | 1.80518 / 25.42 | element 4 |
| 9 | -23.0892 | 1.7116 | air |  |
| 10 | 45.6985 | 4.1799 | 1.51633 / 64.14 | element 5 |
| 11 | -14.7122 | d11 | air | asphere |
| 12 | -13.8395 | 2.4679 | 1.72 / 41.99 | element 6, asphere |
| 13 | -14.7333 | 1.7331 | 1.816 / 46.62 | element 7 |
| 14 | -221.8476 | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | -1.0572 | -9.271E-08 | 9.3414E-09 | -1.6728E-11 | -7.8891E-13 |
| 12 | -1.1666 | 4.4851E-08 | 4.3985E-11 | 4.4643E-12 | -3.4192E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 32.33 | mm | 0.129 | printed | lens table of Embodiment 19 in text.md |
| f_2 | focal length | position 2 | 62.05 | mm | 0.248 | printed | lens table of Embodiment 19 in text.md |
| f_3 | focal length | position 3 | 121.25 | mm | 0.485 | printed | lens table of Embodiment 19 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
