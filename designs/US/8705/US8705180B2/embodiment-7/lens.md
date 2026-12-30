# Zoom lens, 11 elements, 16.146 to 53.852 mm, f/3.61 to 5.76

- lens: US8705180B2/embodiment-7
- source: US8705180B2
- example: Embodiment 7, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.146 to 53.852
- f_number: 3.61 to 5.76
- half_field_deg: 41.53 to 14.87
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens, imaging device and information
device". It has 11 elements and 6 aspheric surfaces. The focal length is 16.146 to 53.852 mm at
f/3.61 to 5.76, with a half field of 41.53 to 14.87 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d9 | d11 | d17 | d21 | d25 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 16.1459 | 3.61 | 41.53 | 1.00003 | 3.56892 | 18.19944 | 7.23212 | 26.76503 | 0.500013 |
| 2 | 29.4867 | not given | not given | 10.81399 | 3.23901 | 7.95884 | 3.3355 | 39.32439 | 0.500029 |
| 3 | 53.8521 | 5.76 | 14.87 | 27.00555 | 4.21342 | 2.50002 | 1.65001 | 52.06792 | 0.500049 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 53.02258 | 1.31 | 1.84666 / 23.78 | element 1 |
| 2 | 35.94362 | 5.46329 | 1.7725 / 49.6 | element 2 |
| 3 | 188.67998 | d3 | air |  |
| 4 | 54.87412 | 0.95512 | 2.001 / 29.13 | element 3 |
| 5 | 10.79646 | 6.44587 | air |  |
| 6 | -51.91885 | 0.8 | 1.7432 / 49.29 | element 4, asphere |
| 7 | 40.63394 | 1.06371 | air | asphere |
| 8 | 31.38598 | 4.08243 | 1.84666 / 23.78 | element 5 |
| 9 | -31.38598 | d9 | air |  |
| 10 | -23.00149 | 0.8 | 1.6516 / 58.55 | element 6 |
| 11 | -97.40089 | d11 | air |  |
| 12 | infinity | 1.39999 | air | stop |
| 13 | 19.57334 | 3.29549 | 1.51633 / 64.06 | element 7, asphere |
| 14 | -25.26589 | 0.1 | air | asphere |
| 15 | 19.46405 | 3.89071 | 1.51742 / 52.43 | element 8 |
| 16 | -19.46405 | 1.40519 | 1.834 / 37.16 | element 9 |
| 17 | 19.46405 | d17 | air |  |
| 18 | 19.69818 | 5.6 | 1.58913 / 61.15 | element 10, asphere |
| 19 | -22.10614 | 0.1 | air | asphere |
| 20 | 38.97349 | 0.80019 | 1.90366 / 31.32 | element 11 |
| 21 | 15.14672 | d21 | air |  |
| 22 | infinity | 0.7 | 1.5377 / 66.6 |  |
| 23 | infinity | 1.5 | air |  |
| 24 | infinity | 0.7 | 1.5 / 64 |  |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 3.46877E-05 | -1.27443E-06 | 1.11921E-08 | -4.40045E-11 |
| 7 | 0 | 6.8617E-06 | -1.34447E-06 | 1.13537E-08 | -4.81564E-11 |
| 13 | 0 | -1.2513E-06 | -4.84014E-08 | 5.40686E-09 | -2.062E-10 |
| 14 | 0 | 2.71708E-05 | -2.3373E-07 | 9.93932E-09 | -2.54318E-10 |
| 18 | -0.65075 | -1.90482E-05 | -3.34777E-08 | -1.71693E-09 | -5.56274E-12 |
| 19 | -0.20854 | 3.63343E-05 | 2.45318E-08 | -2.95008E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.1459 | mm | 0.0646 | printed | lens table of Embodiment 7 in text.md |
| f_2 | focal length | position 2 | 29.4867 | mm | 0.118 | printed | lens table of Embodiment 7 in text.md |
| f_3 | focal length | position 3 | 53.8521 | mm | 0.215 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
