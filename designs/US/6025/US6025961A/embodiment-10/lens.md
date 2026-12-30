# Zoom lens, 7 elements, 7.2 to 20.8 mm, f/3.56 to 5.8

- lens: US6025961A/embodiment-10
- source: US6025961A
- example: Embodiment 10, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.2 to 20.8
- f_number: 3.56 to 5.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system having two lens units". It has 7
elements and one aspheric surface. The focal length is 7.2 to 20.8 mm at f/3.56 to 5.8. The table
gives 3 positions.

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
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d15 | d17 |
|---|---|---|---|---|---|---|
| 1 | 7.2 | 3.56 | not given | 17.273 | 2.857 | 6.117802 |
| 2 | 12.2 | 4.38 | not given | 7.558 | 7.478 | 6.123151 |
| 3 | 20.8 | 5.8 | not given | 1.835 | 15.321 | 6.126112 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.731 | 0.952 | 1.781 / 44.55 | element 1 |
| 2 | 6.618 | 2.476 | air |  |
| 3 | 26.535 | 0.952 | 1.805 / 40.97 | element 2 |
| 4 | 7.583 | 1.127 | air |  |
| 5 | 11.223 | 2.571 | 1.84506 / 23.66 | element 3 |
| 6 | 35.591 | d6 | air | asphere |
| 7 | infinity | 1.5 | air | stop |
| 8 | 11.221 | 2.226 | 1.6228 / 56.88 | element 4 |
| 9 | -36.249 | 0.109 | air |  |
| 10 | 6.585 | 1.683 | 1.6228 / 56.88 | element 5 |
| 11 | 18.995 | 0.355 | air |  |
| 12 | -227.814 | 2.361 | 1.80518 / 25.43 | element 6 |
| 13 | 5.124 | 1.398 | air |  |
| 14 | 13.398 | 1.92 | 1.65446 / 33.86 | element 7 |
| 15 | -25.464 | d15 | air |  |
| 16 | infinity | 3.81 | 1.5168 / 64.2 |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 0 | -2.0241E-04 | -6.1087E-06 | 2.6104E-07 | -7.5184E-09 | -4.5052E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.2 | mm | 0.051 | printed | lens table of Embodiment 10 in text.md |
| f_2 | focal length | position 2 | 12.2 | mm | 0.051 | printed | lens table of Embodiment 10 in text.md |
| f_3 | focal length | position 3 | 20.8 | mm | 0.0832 | printed | lens table of Embodiment 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
