# Zoom lens, 6 elements, 10 to 20 mm, f/4.8 to 9.6

- lens: US5270863A/embodiment-5
- source: US5270863A
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10 to 20
- f_number: 4.8 to 9.6
- half_field_deg: 23 to 12
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 6 elements and
one aspheric surface. The focal length is 10 to 20 mm at f/4.8 to 9.6, with a half field of 23 to 12
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- F-number: not given in the text for every position. No expected value depends on it. Use F/4 for
  drawings.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d12 | d14 |
|---|---|---|---|---|---|---|---|
| 1 | 10 | 4.8 | 23 | 8.919 | 1.44 | 8.162 | 1.15987 |
| 2 | not given | not given | not given | 4.819 | 3.349 | 10.353 | 1.159938 |
| 3 | 20 | 9.6 | 12 | 1 | 1.522 | 16.029 | 1.159778 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 58.2042 | 1 | 1.7725 / 49.66 | element 1 |
| 2 | 6.6201 | 3.1178 | air |  |
| 3 | 7.7987 | 1.9 | 1.64769 / 33.8 | element 2 |
| 4 | 10.9759 | 1.7347 | air |  |
| 5 | infinity | d5 | air | stop |
| 6 | 21.9653 | 2.6 | 1.717 / 47.94 | element 3 |
| 7 | -17.6967 | 0.2 | air |  |
| 8 | 8.1321 | 4.5186 | 1.56732 / 42.83 | element 4 |
| 9 | -10.0748 | 2.3355 | 1.80518 / 25.43 | element 5 |
| 10 | 7.3687 | d10 | air |  |
| 11 | 37.4844 | 1.9 | 1.60342 / 38.01 | element 6, asphere |
| 12 | -29.8221 | d12 | air |  |
| 13 | infinity | 0.6 | 1.51633 / 64.15 |  |
| 14 | infinity | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 11 | 0 | -2.6933E-04 | -4.1289E-06 | 4.8726E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10 | mm | 0.5 | printed | lens table of Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 20 | mm | 0.5 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the table does not mark it. The text says that it stands still together with the first lens
  group, and the table has a plane surface in air just behind that group.
