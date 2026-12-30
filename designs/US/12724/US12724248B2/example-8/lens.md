# Zoom lens, 20 elements, 72.1 to 193.99 mm, f/2.9 to 2.93

- lens: US12724248B2/example-8
- source: US12724248B2
- example: Example 8, in text.md
- type: zoom lens
- elements: 20
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 72.1 to 193.99
- f_number: 2.9 to 2.93
- half_field_deg: 16.57 to 6.12
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by SIGMA CORPORATION from the patent "Large aperture ratio telephoto zoom lens". It has
20 elements and 4 aspheric surfaces. The focal length is 72.1 to 193.99 mm at f/2.9 to 2.93, with a
half field of 16.57 to 6.12 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 13 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d7 | d10 | d12 | d26 | d30 | d32 | d38 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 72.1 | 2.9 | 16.57 | 2 | 15.6405 | 41.487 | 22.2966 | 9.0992 | 11.8887 | 6.3974 | 1.001696 |
| 2 | 118 | 2.88 | 10.07 | 37.5477 | 10.2684 | 18.2771 | 15.3311 | 7.6354 | 12.2998 | 7.45 | 1.001797 |
| 3 | 193.99 | 2.93 | 6.125 | 68.9276 | 7.6702 | 1 | 3.8261 | 3 | 21.3855 | 3 | 1.002032 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 161.2612 | 2 | 1.7859 / 43.94 | element 1 |
| 2 | 88.8085 | 8.0238 | 1.437 / 95.1 | element 2 |
| 3 | -18769.295 | 0.15 | air |  |
| 4 | 90.3783 | 8.0957 | 1.437 / 95.1 | element 3 |
| 5 | -1382.997 | d5 | air |  |
| 6 | 144.5996 | 1.5 | 1.437 / 95.1 | element 4 |
| 7 | 40.7167 | d7 | air |  |
| 8 | -80.071 | 1.1 | 1.55032 / 75.5 | element 5 |
| 9 | 59.5137 | 2.3391 | 1.85883 / 30 | element 6 |
| 10 | 111.7779 | d10 | air |  |
| 11 | 50.2236 | 2.6621 | 1.8707 / 40.73 | element 7 |
| 12 | 90.2415 | d12 | air |  |
| 13 | infinity | 1.2 | air | stop |
| 14 | 54.3696 | 2.9919 | 1.8061 / 40.73 | element 8, asphere |
| 15 | 85.914 | 0.8206 | air |  |
| 16 | 50.1227 | 1.05 | 1.8061 / 33.27 | element 9 |
| 17 | 27.3537 | 7.4203 | 1.437 / 95.1 | element 10 |
| 18 | 2122.4422 | 2.5195 | air |  |
| 19 | -100.225 | 2.3021 | 1.80809 / 22.76 | element 11 |
| 20 | -53.3746 | 1.69 | 1.6935 / 53.2 | element 12 |
| 21 | 65.5912 | 1 | air | asphere |
| 22 | 44.0378 | 8.2424 | 1.437 / 95.1 | element 13 |
| 23 | -41.2416 | 1.05 | 1.85451 / 25.15 | element 14 |
| 24 | 6098.2869 | 0.15 | air |  |
| 25 | 74.3614 | 5.9569 | 1.7645 / 49.09 | element 15, asphere |
| 26 | -59.1317 | d26 | air | asphere |
| 27 | -211.1878 | 2.0479 | 1.86966 / 20.02 | element 16 |
| 28 | -76.881 | 0.15 | air |  |
| 29 | 116.3444 | 0.8 | 1.755 / 52.32 | element 17 |
| 30 | 32.4277 | d30 | air |  |
| 31 | 49.8961 | 5.8423 | 1.651 / 56.24 | element 18 |
| 32 | -105.7753 | d32 | air |  |
| 33 | -145.3165 | 1 | 1.437 / 95.1 | element 19 |
| 34 | 45.562 | 6.4429 | air |  |
| 35 | -38.9684 | 1 | 1.497 / 81.61 | element 20 |
| 36 | -150.5758 | 30.1431 | air |  |
| 37 | infinity | 2.5 | 1.5168 / 64.2 |  |
| 38 | infinity | d38 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 14 | 0 | -1.28686E-06 | -6.05676E-10 | -1.72136E-12 | 1.07979E-15 | 0 | 0 | 0 |
| 21 | 0 | -1.93034E-06 | 1.18261E-08 | -2.32683E-10 | 3.09902E-12 | -2.61886E-14 | 1.3815E-16 | -4.39942E-19 |
| 25 | 6.01468 | -6.39459E-06 | 3.05255E-11 | 4.34344E-12 | -3.5904E-14 | 5.26422E-17 | 0 | 0 |
| 26 | 0.14258 | 4.38571E-07 | -2.00438E-09 | 9.00048E-12 | -3.37262E-14 | 4.21672E-17 | 0 | 0 |

| surface | A18 | A20 |
|---|---|---|
| 14 | 0 | 0 |
| 21 | 7.70257E-22 | -5.65074E-25 |
| 25 | 0 | 0 |
| 26 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 72.1 | mm | 0.288 | printed | lens table of Example 8 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1 | mm | 0.051 | printed | lens table of Example 8 in text.md |
| f_2 | focal length | position 2 | 118 | mm | 0.472 | printed | lens table of Example 8 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1 | mm | 0.059 | printed | lens table of Example 8 in text.md |
| f_3 | focal length | position 3 | 193.99 | mm | 0.776 | printed | lens table of Example 8 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1 | mm | 0.097 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
