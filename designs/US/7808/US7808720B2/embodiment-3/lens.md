# Zoom lens, 6 elements, 6.36 to 18.6 mm, f/2.8 to 5.6

- lens: US7808720B2/embodiment-3
- source: US7808720B2
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.36 to 18.6
- f_number: 2.8 to 5.6
- half_field_deg: 31.2 to 11.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Hoya Corporation from the patent "Standard zoom lens system". It has 6 elements and 6
aspheric surfaces. The focal length is 6.36 to 18.6 mm at f/2.8 to 5.6, with a half field of 31.2 to
11.2 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d9 | d11 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | 6.36 | 2.8 | 31.2 | 12.44 | 3.93 | 2.92 | 0.304316 |
| 2 | 10.7 | 3.9 | 19 | 6.31 | 9.11 | 1.94 | 0.309658 |
| 3 | 18.6 | 5.6 | 11.2 | 1.7 | 16.1 | 1.5 | 0.297025 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 148.181 | 0.7 | 1.7725 / 49.6 | element 1 |
| 2 | 6.763 | 1.4 | air |  |
| 3 | 11.321 | 1.6 | 1.60641 / 27.2 | element 2, asphere |
| 4 | 49.534 | d4 | air | asphere |
| 5 | 5.264 | 1.4 | 1.76802 / 49.3 | element 3, asphere |
| 6 | -27.91 | 0.1 | air | asphere |
| 7 | 16.818 | 1.5 | 1.8061 / 40.9 | element 4 |
| 8 | -6.061 | 0.9 | 1.71736 / 29.5 | element 5 |
| 9 | 3.304 | d9 | air |  |
| 10 | 19.838 | 1.9 | 1.54358 / 55.7 | element 6, asphere |
| 11 | -13.242 | d11 | air | asphere |
| 12 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 13 | infinity | 0.5 | air |  |
| 14 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 15 | infinity | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | -1.0045E-04 | -2.4056E-05 | 1.4601E-06 |
| 4 | 0 | -4.4351E-04 | -1.6507E-05 | -9.1367E-07 |
| 5 | -1 | 1.3059E-04 | 7.0136E-06 | 1.6071E-06 |
| 6 | 0 | 5.2414E-04 | 1.0338E-05 | 1.0924E-06 |
| 10 | 0 | 8.8153E-05 | 8.6423E-06 | 8.3515E-07 |
| 11 | 0 | 3.2272E-04 | -8.708E-06 | 1.6425E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.36 | mm | 0.0254 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 10.7 | mm | 0.051 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 18.6 | mm | 0.0744 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
