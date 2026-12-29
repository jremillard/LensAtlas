# Zoom lens, 7 elements, 8 to 23 mm, f/2.7 to 5.2

- lens: US6597513B2/embodiment-2
- source: US6597513B2
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8 to 23
- f_number: 2.7 to 5.2
- half_field_deg: 31.8 to 11.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Pentax Corporation from the patent "Zoom lens system". It has 7 elements and 4
aspheric surfaces. The focal length is 8 to 23 mm at f/2.7 to 5.2, with a half field of 31.8 to 11.5
degrees. The table gives 3 positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d12 | d14 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 8 | 2.7 | 31.8 | 16.74 | 4.34 | 3.36 | -0.00702 |
| 2 | 13.5 | 3.6 | 19 | 8.18 | 10.13 | 2.94 | -0.018302 |
| 3 | 23 | 5.2 | 11.5 | 3 | 19.26 | 2.26 | -0.029934 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 49.691 | 0.8 | 1.804 / 46.6 | element 1 |
| 2 | 9.063 | 2.32 | air |  |
| 3 | -39.416 | 1 | 1.83481 / 42.7 | element 2 |
| 4 | -549.112 | 0.32 | air |  |
| 5 | 14.353 | 1.8 | 1.84666 / 23.8 | element 3 |
| 6 | 35.235 | d6 | air |  |
| 7 | infinity | 1 | air | stop in the patent, stop |
| 8 | 8.822 | 2.66 | 1.5924 / 68.3 | 7 in the patent, element 4, asphere |
| 9 | -22.665 | 0.15 | air | 8 in the patent, asphere |
| 10 | 11.22 | 2.06 | 1.7725 / 49.6 | 9 in the patent, element 5 |
| 11 | 21.034 | 3 | 1.84666 / 23.8 | 10 in the patent, element 6 |
| 12 | 4.957 | d12 | air | 11 in the patent |
| 13 | 78.382 | 3 | 1.58913 / 61.2 | 12 in the patent, element 7, asphere |
| 14 | -11.839 | d14 | air | 13 in the patent, asphere |
| 15 | infinity | 2.7 | 1.51633 / 64.1 | 14 in the patent |
| 16 | infinity | d16 | air | 15 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 8 | 0 | -1.7519E-04 | 7.4305E-06 | 0 |
| 9 | 0 | 1.5E-04 | 9.6608E-06 | 0 |
| 13 | 0 | 1.3432E-05 | -9.931E-07 | -6.8531E-08 |
| 14 | 0 | 3E-04 | -6E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 13.5 | mm | 0.054 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 23 | mm | 0.092 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
