# Zoom lens, 15 elements, 14.73 to 33.943 mm

- lens: US7286300B2/table-5
- source: US7286300B2
- example: Table 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 14.73 to 33.943
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and image pickup apparatus". It has 15
elements and 6 aspheric surfaces. The focal length is 14.73 to 33.943 mm. The table gives 2
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given.
- Image plane at the printed distance, the last thickness.

| position | focal length | d5 | d13 | d18 | d21 | d23 | d27 |
|---|---|---|---|---|---|---|---|
| 1 | 14.73 | 1 | 27.079 | 6.737 | 2.984 | 5.211 | 5.257 |
| 2 | 33.943 | 8.134 | 6.722 | 5.767 | 3.953 | 7.054 | 18.692 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 500.000 | 1.7 | 1.8467 / 23.785 | element 1 |
| 2 | 89.433 | 4.558 | 1.7292 / 54.674 | element 2 |
| 3 | 30368.607 | 0.2 | air |  |
| 4 | 63.257 | 4.175 | 1.8350 / 42.984 | element 3 |
| 5 | 236.092 | d5 | air |  |
| 6 | -893.765 | 0.2 | 1.5361 / 41.200 | element 4, asphere |
| 7 | 165.419 | 1.5 | 1.8350 / 42.984 | element 5 |
| 8 | 16.144 | 7.827 | air |  |
| 9 | -66.815 | 1.1 | 1.8350 / 42.984 | element 6 |
| 10 | 31.665 | 5.303 | 1.8467 / 23.785 | element 7 |
| 11 | -41.056 | 1.173 | air |  |
| 12 | -30.000 | 1.1 | 1.8350 / 42.984 | element 8 |
| 13 | -67.131 | d13 | air |  |
| 14 | 16.904 | 3.476 | 1.6180 / 63.396 | element 9, asphere |
| 15 | -42.387 | 2.5 | air | asphere |
| 16 | infinity | 3 | air | stop |
| 17 | 30.101 | 0.9 | 1.9229 / 20.880 | element 10 |
| 18 | 15.438 | d18 | air |  |
| 19 | 24.046 | 4.988 | 1.4970 / 81.608 | element 11 |
| 20 | -12.476 | 0.9 | 1.8350 / 42.984 | element 12 |
| 21 | -19.662 | d21 | air |  |
| 22 | -18.069 | 1.6 | 1.8061 / 40.734 | element 13, asphere |
| 23 | -24.363 | d23 | air |  |
| 24 | -11.833 | 1 | 1.7292 / 54.674 | element 14 |
| 25 | -343.116 | 0.2 | air |  |
| 26 | 20.764 | 3.7 | 1.8340 / 37.345 | element 15, asphere |
| 27 | -120.143 | d27 | air | asphere |
| 28 | infinity | 1.2 | 1.5168 / 64.198 | prism, filter or cover glass |
| 29 | infinity | 1.62 | 1.5523 / 63.424 | prism, filter or cover glass |
| 30 | infinity | 1 | air |  |
| 31 | infinity | 0.5 | 1.5567 / 58.649 | prism, filter or cover glass |
| 32 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 1.827E-05 | -3.819E-08 | 5.78E-11 | -5.15E-14 |
| 14 | 0 | -3.253E-05 | -3.77E-08 | 3.48E-10 | -7.49E-12 |
| 15 | 0 | 1.411E-05 | 2.309E-08 | -5.17E-10 | 0 |
| 22 | 0 | 1.125E-04 | -4.59E-07 | 2.68E-09 | 7.51E-14 |
| 26 | 0 | -1.58E-04 | 6.55E-07 | -4.6E-09 | 1.21E-11 |
| 27 | 0 | -2.9E-05 | -2E-07 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.73 | mm | 0.0589 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1 | mm | 0.0112 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 33.943 | mm | 0.136 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1 | mm | 0.0269 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table at every position and real rays on the axis meet at the image
  plane.
- The patent prints other settings, for example for a near object, in a further table. They were not
  read.
