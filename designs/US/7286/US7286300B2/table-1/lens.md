# Zoom lens, 15 elements, 14.726 to 33.938 mm

- lens: US7286300B2/table-1
- source: US7286300B2
- example: Table 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 14.726 to 33.938
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and image pickup apparatus". It has 15
elements and 5 aspheric surfaces. The focal length is 14.726 to 33.938 mm. The table gives 2
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 17.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given.
- Image plane at the printed distance, the last thickness.

| position | focal length | d5 | d14 | d19 | d22 | d24 | d28 |
|---|---|---|---|---|---|---|---|
| 1 | 14.726 | 1 | 28.734 | 8.228 | 3.478 | 5.366 | 5 |
| 2 | 33.938 | 15.354 | 8.866 | 7.546 | 4.159 | 7.173 | 15.943 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 236.679 | 1.8 | 1.8467 / 23.7848 | element 1 |
| 2 | 74.730 | 4.8 | 1.7725 / 49.6243 | element 2 |
| 3 | 404.369 | 0.2 | air |  |
| 4 | 63.998 | 4.387 | 1.8350 / 42.9842 | element 3 |
| 5 | 200.000 | d5 | air |  |
| 6 | -14234.997 | 0.2 | 1.5361 / 41.2000 | element 4, asphere |
| 7 | 139.743 | 1.6 | 1.8350 / 42.9842 | element 5 |
| 8 | 15.504 | 8.212 | air |  |
| 9 | -76.456 | 1.1 | 1.8350 / 42.9842 | element 6 |
| 10 | 31.572 | 0.347 | air |  |
| 11 | 30.386 | 5.02 | 1.8467 / 23.7848 | element 7 |
| 12 | -59.027 | 1.164 | air |  |
| 13 | -38.000 | 1.1 | 1.8350 / 42.9842 | element 8 |
| 14 | -71.863 | d14 | air |  |
| 15 | 17.169 | 4.053 | 1.5831 / 59.4596 | element 9, asphere |
| 16 | -39.298 | 2.5 | air | asphere |
| 17 | infinity | 3 | air | stop |
| 18 | 32.633 | 1.2 | 1.9229 / 20.8835 | element 10 |
| 19 | 15.818 | d19 | air |  |
| 20 | 25.189 | 5.001 | 1.4970 / 81.6084 | element 11 |
| 21 | -15.000 | 0.9 | 1.8340 / 37.3451 | element 12 |
| 22 | -23.528 | d22 | air |  |
| 23 | -74.636 | 2 | 1.8061 / 40.7344 | element 13, asphere |
| 24 | -116.955 | d24 | air |  |
| 25 | -14.063 | 1 | 1.8340 / 37.3451 | element 14 |
| 26 | -102.927 | 0.2 | air |  |
| 27 | 24.380 | 3.091 | 1.8467 / 23.7848 | element 15, asphere |
| 28 | -1000.000 | d28 | air |  |
| 29 | infinity | 1.2 | 1.5168 / 64.1983 | prism, filter or cover glass |
| 30 | infinity | 1.62 | 1.5523 / 63.4241 | prism, filter or cover glass |
| 31 | infinity | 1 | air |  |
| 32 | infinity | 0.5 | 1.5567 / 58.6492 | prism, filter or cover glass |
| 33 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 1.745E-05 | -3.647E-08 | 5.9E-11 | -5.19E-14 |
| 15 | 0 | -3.017E-05 | -6.668E-08 | 4.48E-10 | -3.9E-13 |
| 16 | 0 | 1.724E-05 | -4.398E-08 | 4.88E-10 | 0 |
| 23 | 0 | 4.904E-05 | -1.037E-07 | 3.21E-10 | 2.9E-12 |
| 27 | 0 | -7.598E-05 | 3.521E-07 | -1.64E-09 | 3.9E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.726 | mm | 0.0589 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1 | mm | 0.00736 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 33.938 | mm | 0.136 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1 | mm | 0.017 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table at every position and real rays on the axis meet at the image
  plane.
- The patent prints other settings, for example for a near object, in a further table. They were not
  read.
