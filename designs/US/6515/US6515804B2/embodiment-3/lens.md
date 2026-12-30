# Zoom lens, 7 elements, 4.51 to 12.89 mm, f/2.5 to 4.5

- lens: US6515804B2/embodiment-3
- source: US6515804B2
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.51 to 12.89
- f_number: 2.5 to 4.5
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom optical system". It has 7 elements
and 3 aspheric surfaces. The focal length is 4.51 to 12.89 mm at f/2.5 to 4.5. The table gives 3
positions.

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
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d12 | d19 |
|---|---|---|---|---|---|---|
| 1 | 4.51 | 2.5 | not given | 11.76305 | 3 | 1.682798 |
| 2 | not given | not given | not given | 4.51981 | 7.85398 | 1.706691 |
| 3 | 12.89 | 4.5 | not given | 2 | 12.77399 | 1.688877 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.3352 | 1 | 1.801 / 34.97 | element 1 |
| 2 | 6.2998 | 2.0116 | air |  |
| 3 | 300 | 0.9 | 1.6935 / 53.21 | element 2 |
| 4 | 8.4921 | 0.2 | air | asphere |
| 5 | 7.2576 | 1.5641 | 1.80518 / 25.42 | element 3 |
| 6 | 22.9955 | d6 | air |  |
| 7 | infinity | 1 | air | stop |
| 8 | 9.841 | 1.3962 | 1.58913 / 61.14 | element 4, asphere |
| 9 | -13.6268 | 0.3 | air |  |
| 10 | 3.6135 | 1.7147 | 1.6968 / 55.53 | element 5 |
| 11 | 7.6098 | 0.5 | 1.80518 / 25.42 | element 6 |
| 12 | 2.5736 | d12 | air |  |
| 13 | -569.509 | 1.5368 | 1.58913 / 61.14 | element 7 |
| 14 | -7.3307 | 0.5 | air | asphere |
| 15 | infinity | 0.8 | 1.51633 / 64.14 |  |
| 16 | infinity | 1 | 1.54771 / 62.84 |  |
| 17 | infinity | 0.5 | air |  |
| 18 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | -9.5332E-05 | 1.8422E-05 | -1.0064E-06 | 2.7097E-08 |
| 8 | 0 | -5.4658E-04 | -2.9677E-08 | 4.718E-09 | -3.7363E-08 |
| 14 | 0 | 1.2499E-03 | -6.7022E-05 | 2.3537E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.51 | mm | 0.018 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 12.89 | mm | 0.0516 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
