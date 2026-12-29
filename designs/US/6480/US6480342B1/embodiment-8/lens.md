# Zoom lens, 6 elements, 39.214 to 114.265 mm, f/4.76 to 11.17

- lens: US6480342B1/embodiment-8
- source: US6480342B1
- example: Embodiment 8, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.214 to 114.265
- f_number: 4.76 to 11.17
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 6 elements and 3
aspheric surfaces. The focal length is 39.214 to 114.265 mm at f/4.76 to 11.17. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d12 |
|---|---|---|---|---|---|
| 1 | 39.214 | 4.76 | not given | 11.19 | 10.25 |
| 2 | 68.539 | 7.6 | not given | 4.91 | 35.18 |
| 3 | 114.265 | 11.17 | not given | 1.55 | 74.05 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1.45 | 1.6935 / 53.2 | element 1 |
| 2 | 93.984 | 3.72 | air | asphere |
| 3 | 186.818 | 1.7 | 1.68893 / 31.07 | element 2 |
| 4 | 21.234 | 7.63 | 1.61272 / 58.72 | element 3 |
| 5 | -14.28 | 1 | air |  |
| 6 | infinity | d6 | air | stop |
| 7 | 573.34 | 1.7 | 1.618 / 63.33 | element 4 |
| 8 | 40.656 | 0.5 | air |  |
| 9 | 72.595 | 4.05 | 1.54072 / 47.23 | element 5, asphere |
| 10 | -35.555 | 4.09 | air | asphere |
| 11 | -9.472 | 1.52 | 1.6968 / 55.53 | element 6 |
| 12 | -39.458 | d12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 8.723 | 9.14303E-05 | 5.13349E-07 | 1.20666E-08 | -3.54748E-10 | 3.432E-14 |
| 9 | -7.567 | 6.41926E-05 | 7.80941E-07 | -9.78766E-10 | 1.16969E-10 | 0 |
| 10 | 0 | -3.36938E-05 | 6.53076E-07 | -2.1619E-08 | 3.17099E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.214 | mm | 0.157 | printed | lens table of Embodiment 8 in text.md |
| f_2 | focal length | position 2 | 68.539 | mm | 0.274 | printed | lens table of Embodiment 8 in text.md |
| f_3 | focal length | position 3 | 114.265 | mm | 0.457 | printed | lens table of Embodiment 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
