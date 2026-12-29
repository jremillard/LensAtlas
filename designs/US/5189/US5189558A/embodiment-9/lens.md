# Zoom lens, 9 elements, 6.9 to 38.8 mm, f/2.06 to 2.05

- lens: US5189558A/embodiment-9
- source: US5189558A
- example: Embodiment 9, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.9 to 38.8
- f_number: 2.06 to 2.05
- half_field_deg: 24.5 to 4.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Vari-focal system having short total
length". It has 9 elements and 2 aspheric surfaces. The focal length is 6.9 to 38.8 mm at f/2.06 to
2.05, with a half field of 24.5 to 4.6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d15 | d17 | d19 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.9 | 2.06 | 24.5 | 0.7 | 13.6 | 3.885 | 4.696 | 0.098514 |
| 2 | 16.362 | not given | not given | 7.606 | 6.694 | 2.8 | 5.78 | 0.096146 |
| 3 | 38.8 | 2.05 | 4.6 | 13 | 1.3 | 6.58 | 2 | 0.103089 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 49 | 1.2 | 1.84666 / 23.78 | element 1 |
| 2 | 24.621 | 4.1 | 1.60311 / 60.7 | element 2 |
| 3 | -87.7864 | 0.2 | air |  |
| 4 | 17.6736 | 3.2 | 1.60311 / 60.7 | element 3 |
| 5 | 58.6771 | d5 | air |  |
| 6 | 151.1492 | 0.9 | 1.6968 / 55.52 | element 4 |
| 7 | 7.1029 | 2.65 | air |  |
| 8 | -11.0922 | 0.8 | 1.60311 / 60.7 | element 5 |
| 9 | 10.2657 | 1.8 | 1.84666 / 23.78 | element 6 |
| 10 | 94.4742 | d10 | air |  |
| 11 | infinity | 1.7 | air | stop |
| 12 | 6.3725 | 3.15 | 1.6968 / 55.52 | element 7, asphere |
| 13 | -50.1345 | 0.15 | air |  |
| 14 | 27.7421 | 2.7421 | 1.84666 / 23.78 | element 8 |
| 15 | 5.0177 | d15 | air |  |
| 16 | 7.8414 | 3.4 | 1.60311 / 60.7 | element 9, asphere |
| 17 | -22.6625 | d17 | air |  |
| 18 | infinity | 6 | 1.51633 / 64.15 |  |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 12 | 0 | -3.6365E-04 | -6.6028E-06 | -1.4291E-07 |
| 16 | 0 | -2.7343E-04 | -8.5428E-06 | 2.3185E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.9 | mm | 0.051 | printed | lens table of Embodiment 9 in text.md |
| f_2 | focal length | position 2 | 16.362 | mm | 0.0654 | printed | lens table of Embodiment 9 in text.md |
| f_3 | focal length | position 3 | 38.8 | mm | 0.155 | printed | lens table of Embodiment 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
