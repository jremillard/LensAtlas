# Zoom lens, 12 elements, 18.5 to 53.4 mm, f/3.5 to 5.8

- lens: US10437026B2/example-1
- source: US10437026B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.5 to 53.4
- f_number: 3.5 to 5.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system, imaging apparatus, and method
for zooming the zoom lens system". It has 12 elements and one aspheric surface. The focal length is
18.5 to 53.4 mm at f/3.5 to 5.8. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d11 | d15 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 18.5 | 3.5 | not given | 30.53 | 1.85 | 12.04 | 38.07973 |
| 2 | 35.1 | 4.5 | not given | 9.36 | 7.24 | 6.64 | 51.376356 |
| 3 | 53.4 | 5.8 | not given | 2.64 | 11.5 | 2.38 | 65.899148 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 173.629 | 1.5 | 1.5168 / 64.12 | element 1 |
| 2 | 19.129 | 0.3 | 1.5539 / 38.09 | element 2 |
| 3 | 16.519 | 18 | air | asphere |
| 4 | 376.908 | 1.3 | 1.5168 / 64.12 | element 3 |
| 5 | 26.093 | 3.3 | 1.7552 / 27.51 | element 4 |
| 6 | 47.125 | d6 | air |  |
| 7 | 40.729 | 2.2 | 1.5168 / 64.12 | element 5 |
| 8 | -50.2 | 0.3 | air |  |
| 9 | 21.5 | 3.9 | 1.5168 / 64.12 | element 6 |
| 10 | -44.106 | 1.7 | 1.7408 / 27.79 | element 7 |
| 11 | 104.215 | d11 | air |  |
| 12 | infinity | 1.8 | air | stop |
| 13 | -53.374 | 2.4 | 1.8052 / 25.43 | element 8 |
| 14 | -16.56 | 0.9 | 1.7725 / 49.61 | element 9 |
| 15 | 38.304 | d15 | air |  |
| 16 | -113.888 | 2.5 | 1.5168 / 64.12 | element 10 |
| 17 | -21.331 | 0.1 | air |  |
| 18 | 41.108 | 5.1 | 1.5182 / 58.89 | element 11 |
| 19 | -16.154 | 1 | 1.7174 / 29.52 | element 12 |
| 20 | -87.76 | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -1 | 1.1497E-05 | 3.7742E-09 | 2.1846E-11 | -9.3974E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.5 | mm | 0.074 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.1 | mm | 0.152 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 35.1 | mm | 0.14 | printed | lens table of Example 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 51.38 | mm | 0.206 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 53.4 | mm | 0.214 | printed | lens table of Example 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 65.9 | mm | 0.264 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 3: the patent prints κ = 0 in a formula with the root of 1 - κ h²/r², where a sphere has κ
  = 1. That is a parabola, K = -1. This file had K = 0 before. With K = -1 the blur on the axis is
  about 7 times smaller, and over the field about 6 times.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Conic of surface 3: the table prints 1 for the conical coefficient, which would be a sphere (K =
  0) in the equation of the patent. With it the lens is far from sharp at the long focal lengths.
  With K = -1 all positions are sharp. Example 11, whose surface 3 is alike, prints 0, which is K =
  -1.
