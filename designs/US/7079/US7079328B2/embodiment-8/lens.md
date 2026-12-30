# Zoom lens, 8 elements, 5.6 to 16.8 mm, f/2.8 to 5.08

- lens: US7079328B2/embodiment-8
- source: US7079328B2
- example: Embodiment 8, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.6 to 16.8
- f_number: 2.8 to 5.08
- half_field_deg: 29.43 to 9.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Path-bending zoom optical system". It has 8
elements and 4 aspheric surfaces. The focal length is 5.6 to 16.8 mm at f/2.8 to 5.08, with a half
field of 29.43 to 9.7 degrees. The table gives 3 positions.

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
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d11 | d13 |
|---|---|---|---|---|---|---|
| 1 | 5.6 | 2.8 | 29.435 | 12.6672 | 3 | 3.0928 |
| 2 | 9.699 | 3.85 | 16.895 | 7.0869 | 4.1455 | 7.5276 |
| 3 | 16.8 | 5.085 | 9.7 | 2 | 7.6837 | 9.0763 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -12.52 | 8.3 | 1.5091 / 56.2 | element 1, asphere |
| 2 | infinity | 1.58 | air |  |
| 3 | -9.42 | 1.1 | 1.744 / 44.8 | element 2 |
| 4 | 6.49 | 2.58 | 1.6989 / 30.1 | element 3 |
| 5 | -27.57 | d5 | air |  |
| 6 | infinity | 0 | air | stop |
| 7 | 6.84 | 3.82 | 1.4875 / 70.2 | element 4, asphere |
| 8 | -16.44 | 0.1 | air |  |
| 9 | 10.51 | 1.82 | 1.6204 / 60.3 | element 5 |
| 10 | -16.81 | 1.1 | 1.7552 / 27.5 | element 6 |
| 11 | 17.76 | d11 | air | asphere |
| 12 | 28.57 | 1.3 | 1.6667 / 48.3 | element 7 |
| 13 | 4.68 | d13 | air |  |
| 14 | 22.61 | 2.3 | 1.5174 / 52.4 | element 8 |
| 15 | -6.3 | 0.44 | air | asphere |
| 16 | infinity | 1.2 | 1.5163 / 64.1 |  |
| 17 | infinity | 1.34 | 1.5477 / 62.8 |  |
| 18 | infinity | 0.3 | air |  |
| 19 | infinity | 0.75 | 1.5163 / 64.1 |  |
| 20 | infinity | 1.19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 3.5644E-04 | -9.242E-07 | 0 |
| 7 | 0 | -2.5223E-04 | -4.8904E-06 | -4.5376E-08 |
| 11 | 0 | 7.19E-04 | 3.9484E-06 | 8.4844E-07 |
| 15 | 0 | 1.3799E-03 | -2.3288E-05 | 5.4928E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.6 | mm | 0.051 | printed | lens table of Embodiment 8 in text.md |
| f_2 | focal length | position 2 | 9.699 | mm | 0.0388 | printed | lens table of Embodiment 8 in text.md |
| f_3 | focal length | position 3 | 16.8 | mm | 0.0672 | printed | lens table of Embodiment 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
