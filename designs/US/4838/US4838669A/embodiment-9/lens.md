# Zoom lens, 7 elements, 35 to 70 mm, f/4.5 to 5.6

- lens: US4838669A/embodiment-9
- source: US4838669A
- example: Embodiment 9, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 35 to 70
- f_number: 4.5 to 5.6
- half_field_deg: 31.7 to 17.15
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Compact zoom lens system". It has 7
elements and one aspheric surface. The focal length is 35 to 70 mm at f/4.5 to 5.6, with a half
field of 31.7 to 17.15 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d15 |
|---|---|---|---|---|---|
| 1 | 35 | 4.5 | 31.7 | 11.545 | 7.000135 |
| 2 | 50 | not given | not given | 5.518 | 21.757667 |
| 3 | 70 | 5.6 | 17.15 | 1.501 | 41.429011 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.773 | 2.95 | 1.717 / 47.94 | element 1 |
| 2 | 65.441 | 1.46 | air |  |
| 3 | -21.16 | 1.6 | 1.834 / 37.16 | element 2 |
| 4 | 51.134 | 2.72 | air |  |
| 5 | 27.701 | 4.65 | 1.51633 / 64.15 | element 3 |
| 6 | -28.122 | 0.15 | air |  |
| 7 | 62.038 | 2.66 | 1.51633 / 64.15 | element 4 |
| 8 | -25.17 | 1.48 | air | asphere |
| 9 | infinity | d9 | air | stop |
| 10 | 180.006 | 2.85 | 1.51742 / 52.41 | element 5 |
| 11 | -19.4 | 0.15 | air |  |
| 12 | -38.117 | 1.19 | 1.72916 / 54.68 | element 6 |
| 13 | 68.543 | 5.05 | air |  |
| 14 | -12.084 | 1.75 | 1.72916 / 54.68 | element 7 |
| 15 | -35.726 | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 |
|---|---|---|---|---|---|
| 8 | -0.0085 | 3.6829E-05 | 9.259E-08 | 1.4435E-09 | -1.5887E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 35 | mm | 0.14 | printed | lens table of Embodiment 9 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Embodiment 9 in text.md |
| f_3 | focal length | position 3 | 70 | mm | 0.28 | printed | lens table of Embodiment 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
