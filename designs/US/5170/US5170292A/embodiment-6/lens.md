# Zoom lens, 14 elements, 28.65 to 102 mm, f/4.65 to 7.64

- lens: US5170292A/embodiment-6
- source: US5170292A
- example: Embodiment 6, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.65 to 102
- f_number: 4.65 to 7.64
- half_field_deg: 36 to 12
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Wide-angle zoom lens system". It has 14
elements and 3 aspheric surfaces. The focal length is 28.65 to 102 mm at f/4.65 to 7.64, with a half
field of 36 to 12 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d15 | d25 | d29 |
|---|---|---|---|---|---|---|---|
| 1 | 28.65 | 4.65 | 36 | 3.115 | 9.133 | 14.66 | 10.684205 |
| 2 | 54 | not given | not given | 10.595 | 7.084 | 5.645 | 39.304011 |
| 3 | 102 | 7.64 | 12 | 20.135 | 4.946 | 0.005 | 85.200054 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 277.3145 | 1.45 | 1.834 / 37.16 | element 1 |
| 2 | 33.6428 | 8.6961 | air | asphere |
| 3 | 1318.5041 | 5.8 | 1.67 / 57.33 | element 2 |
| 4 | -160.9367 | 3.074 | air |  |
| 5 | 50.6574 | 8.0469 | 1.603 / 65.48 | element 3 |
| 6 | -51.2298 | d6 | air |  |
| 7 | -30.7906 | 1.45 | 1.83481 / 42.72 | element 4 |
| 8 | 24.071 | 0.7678 | air |  |
| 9 | 31.9068 | 4.25 | 1.80518 / 25.43 | element 5 |
| 10 | -60.1435 | 1.4107 | air |  |
| 11 | -52.3708 | 1.7 | 1.83481 / 42.72 | element 6, asphere |
| 12 | -50.6366 | 3.4578 | air |  |
| 13 | -1960.4425 | 2.2 | 1.6968 / 56.49 | element 7 |
| 14 | -49.4049 | 1.1 | air |  |
| 15 | infinity | d15 | air | stop |
| 16 | -163.9331 | 1.25 | 1.834 / 37.16 | element 8 |
| 17 | 27.127 | 0.2015 | air |  |
| 18 | 28.3458 | 4.85 | 1.51728 / 69.56 | element 9 |
| 19 | -19.461 | 0.2151 | air |  |
| 20 | 237.0372 | 3.25 | 1.69942 / 45.25 | element 10 |
| 21 | -38.0706 | 1.3243 | air |  |
| 22 | -18.4688 | 1.25 | 1.7838 / 26.12 | element 11 |
| 23 | -68.7715 | 0.8112 | air |  |
| 24 | -754.7782 | 4 | 1.617 / 62.79 | element 12 |
| 25 | -21.2998 | d25 | air |  |
| 26 | -47.1603 | 3.55 | 1.84666 / 23.78 | element 13 |
| 27 | -22.9476 | 1.3024 | air |  |
| 28 | -19.6796 | 0.85 | 1.726 / 53.56 | element 14, asphere |
| 29 | 38.256 | d29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | 8.0884E-07 | 3.9895E-10 | 6.3256E-12 | -1.4867E-14 |
| 11 | 0 | -5.7668E-07 | 6.2593E-09 | 7.3608E-11 | -3.0724E-13 |
| 28 | 0 | 9.727E-06 | -4.0654E-09 | -3.2428E-12 | -2.1138E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.65 | mm | 0.115 | printed | lens table of Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 54 | mm | 0.216 | printed | lens table of Embodiment 6 in text.md |
| f_3 | focal length | position 3 | 102 | mm | 0.408 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
