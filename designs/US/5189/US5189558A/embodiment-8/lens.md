# Zoom lens, 9 elements, 6.9 to 38.8 mm, f/1.44 to 2.04

- lens: US5189558A/embodiment-8
- source: US5189558A
- example: Embodiment 8, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.9 to 38.8
- f_number: 1.44 to 2.04
- half_field_deg: 24.5 to 4.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Vari-focal system having short total
length". It has 9 elements and 2 aspheric surfaces. The focal length is 6.9 to 38.8 mm at f/1.44 to
2.04, with a half field of 24.5 to 4.6 degrees. The table gives 3 positions.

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
| 1 | 6.9 | 1.44 | 24.5 | 0.6 | 13.523 | 3.589 | 3.892 | 0.131582 |
| 2 | 16.362 | not given | not given | 7.48 | 6.644 | 2.2 | 5.281 | 0.131092 |
| 3 | 38.8 | 2.04 | 4.6 | 12.823 | 1.3 | 5.481 | 2 | 0.132286 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 41.7937 | 1.2 | 1.84666 / 23.78 | element 1 |
| 2 | 22.8622 | 4.1 | 1.60311 / 60.7 | element 2 |
| 3 | -118.8556 | 0.2 | air |  |
| 4 | 19.1412 | 3 | 1.60311 / 60.7 | element 3 |
| 5 | 73.3694 | d5 | air |  |
| 6 | 80.3217 | 0.9 | 1.6968 / 55.52 | element 4 |
| 7 | 7.7697 | 2.8 | air |  |
| 8 | -11.2903 | 0.8 | 1.60311 / 60.7 | element 5 |
| 9 | 10.5774 | 2 | 1.84666 / 23.78 | element 6 |
| 10 | 37.1339 | d10 | air |  |
| 11 | infinity | 1.7 | air | stop |
| 12 | 7.95 | 4.6 | 1.6968 / 55.52 | element 7, asphere |
| 13 | -30.1367 | 0.2 | air |  |
| 14 | 29.28 | 3.7303 | 1.84666 / 23.78 | element 8 |
| 15 | 6.0792 | d15 | air |  |
| 16 | 7.5823 | 3.1 | 1.60311 / 60.7 | element 9, asphere |
| 17 | -32.4893 | d17 | air |  |
| 18 | infinity | 6 | 1.51633 / 64.15 |  |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 12 | 0 | -2.5835E-04 | -3.0075E-06 | -3.2127E-08 |
| 16 | 0 | -3.6853E-04 | 7.4935E-06 | -5.2612E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.9 | mm | 0.051 | printed | lens table of Embodiment 8 in text.md |
| f_2 | focal length | position 2 | 16.362 | mm | 0.0654 | printed | lens table of Embodiment 8 in text.md |
| f_3 | focal length | position 3 | 38.8 | mm | 0.155 | printed | lens table of Embodiment 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
