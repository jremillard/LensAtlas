# Zoom lens, 11 elements, 36.2 to 101.3 mm, f/4.65 to 6.7

- lens: US5004329A/embodiment-1
- source: US5004329A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.2 to 101.3
- f_number: 4.65 to 6.7
- half_field_deg: 30.95 to 11.95
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Vari-focal lens system". It has 11
elements and 2 aspheric surfaces. The focal length is 36.2 to 101.3 mm at f/4.65 to 6.7, with a half
field of 30.95 to 11.95 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 10.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d15 | d20 |
|---|---|---|---|---|---|---|
| 1 | 36.2 | 4.65 | 30.95 | 1.6 | 11.166 | 6.993085 |
| 2 | 60.5 | not given | not given | 9.526 | 5.226 | 21.645926 |
| 3 | 101.3 | 6.7 | 11.95 | 13.236 | 1 | 47.568584 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.7412 | 1 | 1.834 / 37.16 | element 1 |
| 2 | 13.0041 | 3.2 | 1.6516 / 58.52 | element 2 |
| 3 | 19.5652 | 0.15 | air |  |
| 4 | 14.972 | 3.4 | 1.60311 / 60.7 | element 3 |
| 5 | 51.5777 | d5 | air |  |
| 6 | -18.7354 | 0.8 | 1.7725 / 49.66 | element 4 |
| 7 | 41.2491 | 1.5268 | air |  |
| 8 | 38.8962 | 2 | 1.84666 / 23.78 | element 5 |
| 9 | -42.487 | 1 | air |  |
| 10 | infinity | 1 | air | stop |
| 11 | 30.0121 | 2.2 | 1.60311 / 60.7 | element 6 |
| 12 | -23.5046 | 0.5958 | air |  |
| 13 | -18.2075 | 0.8 | 1.78472 / 25.68 | element 7 |
| 14 | 45.1166 | 2.4 | 1.60311 / 60.7 | element 8 |
| 15 | -14.2181 | d15 | air | asphere |
| 16 | -25.4568 | 1 | 1.7725 / 49.66 | element 9, asphere |
| 17 | 91.1415 | 3.2 | 1.80518 / 25.43 | element 10 |
| 18 | -34.4207 | 3.8 | air |  |
| 19 | -12.468 | 1.2 | 1.7725 / 49.66 | element 11 |
| 20 | -36.8324 | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 15 | -2.1019 | -1.3146E-05 | 8.8522E-09 |
| 16 | -8.8201 | -9.1236E-06 | 3.3805E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.2 | mm | 0.145 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 60.5 | mm | 0.242 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 101.3 | mm | 0.405 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
