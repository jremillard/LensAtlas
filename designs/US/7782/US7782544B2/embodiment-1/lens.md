# Zoom lens, 12 elements, 4.84 to 46.53 mm, f/1.85 to 2.4

- lens: US7782544B2/embodiment-1
- source: US7782544B2
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.84 to 46.53
- f_number: 1.85 to 2.4
- half_field_deg: 28.7 to 3.25
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and image pickup apparatus
including the same". It has 12 elements and one aspheric surface. The focal length is 4.84 to 46.53
mm at f/1.85 to 2.4, with a half field of 28.7 to 3.25 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d20 | d23 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.84 | 1.85 | 28.7 | 0.6 | 15.91 | 4.66 | 5.6 | 1.043687 |
| 2 | 27.6 | not given | not given | 13.46 | 3.05 | 2.12 | 8.14 | 1.033229 |
| 3 | 46.53 | 2.4 | 3.25 | 15.73 | 0.78 | 5.81 | 4.45 | 1.021815 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 44.21 | 1.1 | 1.84666 / 23.9 | element 1 |
| 2 | 21.67 | 4.36 | 1.60311 / 60.6 | element 2 |
| 3 | -206.338 | 0.17 | air |  |
| 4 | 18.632 | 2.64 | 1.7725 / 49.6 | element 3 |
| 5 | 51.168 | d5 | air |  |
| 6 | 36.639 | 0.6 | 1.84666 / 23.9 | element 4 |
| 7 | 6.127 | 2.03 | air |  |
| 8 | -15.346 | 0.6 | 1.7725 / 49.6 | element 5 |
| 9 | 15.346 | 1.7 | air |  |
| 10 | 14.363 | 2.2 | 1.84666 / 23.9 | element 6 |
| 11 | -11.482 | 0.08 | air |  |
| 12 | -10.208 | 0.6 | 1.7725 / 49.6 | element 7 |
| 13 | 46.394 | d13 | air |  |
| 14 | 8.901 | 2.19 | 1.6935 / 53.2 | element 8, asphere |
| 15 | 164.324 | 1.26 | air |  |
| 16 | infinity | 2.15 | air | stop |
| 17 | 17.939 | 0.6 | 1.84666 / 23.9 | element 9 |
| 18 | 7.672 | 0.48 | air |  |
| 19 | 15.794 | 1.35 | 1.60311 / 60.6 | element 10 |
| 20 | -127.786 | d20 | air |  |
| 21 | 12.124 | 2.75 | 1.713 / 53.9 | element 11 |
| 22 | -8.931 | 0.6 | 1.84666 / 23.9 | element 12 |
| 23 | -42.572 | d23 | air |  |
| 24 | infinity | 2.4 | 1.51633 / 64.1 |  |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 14 | -0.19147 | -1.2085E-04 | -8.6863E-07 | 1.3601E-08 | -2.889E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.84 | mm | 0.0194 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 27.6 | mm | 0.11 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 46.53 | mm | 0.186 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
