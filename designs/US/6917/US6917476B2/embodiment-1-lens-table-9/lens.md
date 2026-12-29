# Zoom lens, 6 elements, 5.8 to 17.4 mm, f/2.7 to 5.3

- lens: US6917476B2/embodiment-1-lens-table-9
- source: US6917476B2
- example: Embodiment 1 lens table 9, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.8 to 17.4
- f_number: 2.7 to 5.3
- half_field_deg: 32.9 to 11.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PENTAX Corporation from the patent "Zoom lens system". It has 6 elements and 5
aspheric surfaces. The focal length is 5.8 to 17.4 mm at f/2.7 to 5.3, with a half field of 32.9 to
11.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d9 | d11 | d13 |
|---|---|---|---|---|---|---|---|
| 1 | 5.8 | 2.7 | 32.9 | 15.67 | 3.31 | 2.41 | -0.006827 |
| 2 | 9.6 | 3.5 | 20.6 | 7.8 | 7.03 | 2.21 | 0.000236 |
| 3 | 17.4 | 5.3 | 11.7 | 2.4 | 14.18 | 1.84 | -0.017282 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 268.33 | 0.7 | 1.804 / 46.6 | element 1 |
| 2 | 7.096 | 1.7 | air |  |
| 3 | 14.686 | 1.8 | 1.80518 / 25.4 | element 2, asphere |
| 4 | 72.515 | d4 | air | asphere |
| 5 | 6.007 | 1.8 | 1.58313 / 59.4 | element 3, asphere |
| 6 | -17.088 | 0.2 | air | asphere |
| 7 | 9.924 | 1.8 | 1.834 / 37.2 | element 4 |
| 8 | -32.841 | 1.8 | 1.80518 / 25.4 | element 5 |
| 9 | 3.576 | d9 | air |  |
| 10 | 20.607 | 1.9 | 1.6935 / 53.2 | element 6, asphere |
| 11 | -14.899 | d11 | air |  |
| 12 | infinity | 2 | 1.51633 / 64.1 |  |
| 13 | infinity | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | -2.9267E-04 | 7.8926E-06 | 1.3E-07 |
| 4 | 0 | -5.2191E-04 | 1.201E-05 | -6.9884E-08 |
| 5 | 0 | -4.7282E-04 | -4.9028E-06 | 2.7635E-06 |
| 6 | 0 | 4.575E-04 | 9.411E-06 | 2.2957E-06 |
| 10 | 0 | -1.0177E-04 | 6.4984E-06 | -1.3413E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.8 | mm | 0.051 | printed | lens table of Embodiment 1 lens table 9 in text.md |
| f_2 | focal length | position 2 | 9.6 | mm | 0.051 | printed | lens table of Embodiment 1 lens table 9 in text.md |
| f_3 | focal length | position 3 | 17.4 | mm | 0.0696 | printed | lens table of Embodiment 1 lens table 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
