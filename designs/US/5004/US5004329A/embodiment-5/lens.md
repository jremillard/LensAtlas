# Zoom lens, 12 elements, 36.2 to 101.3 mm, f/4.65 to 6.7

- lens: US5004329A/embodiment-5
- source: US5004329A
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.2 to 101.3
- f_number: 4.65 to 6.7
- half_field_deg: 31 to 11.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Vari-focal lens system". It has 12
elements and 2 aspheric surfaces. The focal length is 36.2 to 101.3 mm at f/4.65 to 6.7, with a half
field of 31 to 11.9 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d15 | d22 |
|---|---|---|---|---|---|---|
| 1 | 36.2 | 4.65 | 31 | 1.6 | 11.1 | 6.989249 |
| 2 | 60.5 | not given | not given | 9.544 | 5.089 | 21.828541 |
| 3 | 101.3 | 6.7 | 11.9 | 13.314 | 0.8 | 48.023699 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.9075 | 1 | 1.834 / 37.16 | element 1 |
| 2 | 13.1805 | 3.2 | 1.6516 / 58.52 | element 2 |
| 3 | 19.47 | 0.15 | air |  |
| 4 | 15.0759 | 3.4 | 1.60311 / 60.7 | element 3 |
| 5 | 54.0081 | d5 | air |  |
| 6 | -18.6984 | 0.8 | 1.7725 / 49.66 | element 4 |
| 7 | 39.6705 | 1.4897 | air |  |
| 8 | 40.0788 | 2 | 1.84666 / 23.78 | element 5 |
| 9 | -42.6066 | 1 | air |  |
| 10 | infinity | 1 | air | stop |
| 11 | 29.3745 | 2.4 | 1.60311 / 60.7 | element 6 |
| 12 | -23.3151 | 0.5556 | air |  |
| 13 | -18.2602 | 0.8 | 1.78472 / 25.68 | element 7 |
| 14 | 48.918 | 2.4 | 1.60311 / 60.7 | element 8 |
| 15 | -14.1669 | d15 | air | asphere |
| 16 | -28.5254 | 1 | 1.7725 / 49.66 | element 9, asphere |
| 17 | 186.1573 | 3.2 | 1.80518 / 25.43 | element 10 |
| 18 | -29.4093 | 2.2 | air |  |
| 19 | -14.9628 | 1 | 1.7725 / 49.66 | element 11 |
| 20 | -20.8945 | 1.4 | air |  |
| 21 | -15.7447 | 1 | 1.7725 / 49.66 | element 12 |
| 22 | -47.4969 | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 15 | -2.0755 | -1.3021E-05 | -4.7845E-08 |
| 16 | -10.9593 | -5.4791E-06 | 2.3528E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.2 | mm | 0.145 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 60.5 | mm | 0.242 | printed | lens table of Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 101.3 | mm | 0.405 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
