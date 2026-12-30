# Zoom lens, 8 elements, 5.6 to 16.8 mm, f/2.8 to 5.3

- lens: US7079328B2/embodiment-17
- source: US7079328B2
- example: Embodiment 17, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.6 to 16.8
- f_number: 2.8 to 5.3
- half_field_deg: 28.98 to 9.71
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Path-bending zoom optical system". It has 8
elements and 4 aspheric surfaces. The focal length is 5.6 to 16.8 mm at f/2.8 to 5.3, with a half
field of 28.98 to 9.71 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d11 | d13 |
|---|---|---|---|---|---|---|
| 1 | 5.6 | 2.8 | 28.98 | 11.8478 | 3 | 3.0702 |
| 2 | 9.699 | 3.923 | 16.84 | 6.7318 | 4.2371 | 6.9491 |
| 3 | 16.8 | 5.305 | 9.71 | 2 | 7.7149 | 8.2032 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -11.81 | 11 | 1.5091 / 56.2 | element 1, asphere |
| 2 | infinity | 0.78 | air |  |
| 3 | -7.63 | 1.1 | 1.744 / 44.8 | element 2 |
| 4 | 7.85 | 2.11 | 1.6889 / 31.1 | element 3 |
| 5 | -20.65 | d5 | air |  |
| 6 | 6.33 | 2.04 | 1.5163 / 64.1 | element 4 |
| 7 | -97.15 | 0.1 | air |  |
| 8 | infinity | 1.4 | air | stop |
| 9 | 6.95 | 1.97 | 1.4875 / 70.2 | element 5, asphere |
| 10 | -14.09 | 1.1 | 1.7552 / 27.5 | element 6 |
| 11 | 48.49 | d11 | air | asphere |
| 12 | 39.94 | 1.3 | 1.7552 / 27.5 | element 7 |
| 13 | 4.42 | d13 | air |  |
| 14 | 35.19 | 2.3 | 1.6727 / 32.1 | element 8 |
| 15 | -7.17 | 0.1 | air | asphere |
| 16 | infinity | 1.2 | 1.5163 / 64.1 |  |
| 17 | infinity | 1.34 | 1.5477 / 62.8 |  |
| 18 | infinity | 0.3 | air |  |
| 19 | infinity | 0.75 | 1.5163 / 64.1 |  |
| 20 | infinity | 1.19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 4.2589E-04 | -1.7596E-06 | 1.3861E-08 |
| 9 | 0 | -3.6948E-04 | -7.2199E-07 | -2.2995E-06 |
| 11 | 0 | 1.0175E-03 | 2.5026E-06 | 3.6653E-08 |
| 15 | 0 | 9.3996E-04 | -1.6153E-05 | 2.5735E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.6 | mm | 0.051 | printed | lens table of Embodiment 17 in text.md |
| f_2 | focal length | position 2 | 9.699 | mm | 0.0388 | printed | lens table of Embodiment 17 in text.md |
| f_3 | focal length | position 3 | 16.8 | mm | 0.0672 | printed | lens table of Embodiment 17 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
