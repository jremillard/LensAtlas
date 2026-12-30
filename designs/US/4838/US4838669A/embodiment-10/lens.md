# Zoom lens, 6 elements, 35 to 70 mm, f/4.5 to 5.6

- lens: US4838669A/embodiment-10
- source: US4838669A
- example: Embodiment 10, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 35 to 70
- f_number: 4.5 to 5.6
- half_field_deg: 31.7 to 17.15
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Compact zoom lens system". It has 6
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
- Stop: surface 7.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d13 |
|---|---|---|---|---|---|
| 1 | 35 | 4.5 | 31.7 | 10.705 | 7.001231 |
| 2 | 50 | not given | not given | 5.182 | 21.110532 |
| 3 | 70 | 5.6 | 17.15 | 1.5 | 39.923419 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.126 | 3.01 | 1.7495 / 35.27 | element 1 |
| 2 | 32.003 | 2 | air |  |
| 3 | -22.056 | 1.61 | 1.84666 / 23.88 | element 2 |
| 4 | -67.681 | 6.81 | air |  |
| 5 | 20.159 | 3.01 | 1.51602 / 56.8 | element 3 |
| 6 | -21.428 | 1.48 | air | asphere |
| 7 | infinity | d7 | air | stop |
| 8 | -128.182 | 2.84 | 1.51454 / 54.69 | element 4 |
| 9 | -17.609 | 0.15 | air |  |
| 10 | -37.495 | 1.2 | 1.744 / 44.73 | element 5 |
| 11 | 199.858 | 5.03 | air |  |
| 12 | -11.474 | 1.75 | 1.72916 / 54.68 | element 6 |
| 13 | -37.331 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | -0.0121 | 5.9295E-05 | 4.8873E-08 | 1.709E-09 | -1.7692E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 35 | mm | 0.14 | printed | lens table of Embodiment 10 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Embodiment 10 in text.md |
| f_3 | focal length | position 3 | 70 | mm | 0.28 | printed | lens table of Embodiment 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
