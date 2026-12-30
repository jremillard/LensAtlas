# Zoom lens, 17 elements, 18.5399 to 194.9318 mm, f/3.6232 to 6.3201

- lens: US9030754B2/table-7
- source: US9030754B2
- example: Table 7, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.5399 to 194.9318
- f_number: 3.6232 to 6.3201
- half_field_deg: 39.5445 to 4.1751
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Tamron Co., Ltd. from the patent "Zoom lens". It has 17 elements and 5 aspheric
surfaces. The focal length is 18.5399 to 194.9318 mm at f/3.6232 to 6.3201, with a half field of
39.5445 to 4.1751 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d13 | d24 | d32 |
|---|---|---|---|---|---|---|---|
| 1 | 18.5399 | 3.6232 | 39.5445 | 1.5754 | 26.7185 | 8.438 | 43.6322 |
| 2 | 60.1154 | 5.2074 | 13.2602 | 25.316 | 11.0456 | 1.7552 | 77.6909 |
| 3 | 194.9318 | 6.3201 | 4.1751 | 48.3736 | 1.8 | 1.3513 | 97.8393 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 80.2915 | 1.2 | 1.84666 / 23.78 | element 1 |
| 2 | 52.6354 | 6.6 | 1.49700 / 81.61 | element 2 |
| 3 | -1504.2080 | 0.2 | air |  |
| 4 | 48.7703 | 4.4 | 1.51742 / 52.15 | element 3 |
| 5 | 182.8452 | d5 | air |  |
| 6 | 127.4384 | 1.1 | 1.83481 / 42.72 | element 4 |
| 7 | 11.4058 | 6.45 | air |  |
| 8 | -22.0295 | 1 | 1.53500 / 55.73 | element 5, asphere |
| 9 | -166.2313 | 0.2 | air | asphere |
| 10 | 64.2442 | 4.2 | 1.80518 / 25.46 | element 6 |
| 11 | -21.2244 | 0.45 | air |  |
| 12 | -17.4752 | 0.7 | 1.77250 / 49.62 | element 7 |
| 13 | -155.8897 | d13 | air |  |
| 14 | infinity | 0.9 | air | stop |
| 15 | 32.6419 | 3.5 | 1.48749 / 70.44 | element 8 |
| 16 | -28.1506 | 1.5924 | air |  |
| 17 | 26.4974 | 3.2 | 1.48749 / 70.44 | element 9 |
| 18 | -109.3432 | 0.8 | air |  |
| 19 | -29.9711 | 0.8 | 1.84666 / 23.78 | element 10 |
| 20 | -85.4292 | 2.1097 | air |  |
| 21 | -48.1844 | 0.2 | 1.51460 / 49.96 | element 11, asphere |
| 22 | -46.7946 | 0.7 | 1.83400 / 37.34 | element 12 |
| 23 | 18.0979 | 3 | 1.80518 / 25.46 | element 13 |
| 24 | 301.6141 | d24 | air |  |
| 25 | 65.5875 | 1.2 | 1.53500 / 55.73 | element 14, asphere |
| 26 | 75.5606 | 0.4 | air | asphere |
| 27 | 42.6692 | 5.6 | 1.51680 / 64.20 | element 15 |
| 28 | -19.3982 | 0.2 | air |  |
| 29 | -39.2704 | 0.8 | 1.90366 / 31.31 | element 16 |
| 30 | 29.0278 | 0.3 | air |  |
| 31 | 34.1870 | 4.5 | 1.61293 / 37.00 | element 17 |
| 32 | -35.7927 | d32 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0 | 2.41367E-05 | -7.38433E-08 | -8.72787E-09 | 3.81661E-11 |
| 9 | 0 | -2.66825E-05 | -2.95427E-07 | -6.67029E-09 | 2.59262E-11 |
| 21 | 0 | 1.12063E-05 | -2.06629E-08 | 5.73517E-10 | -3.92896E-12 |
| 25 | 0 | 3.53392E-05 | -4.51371E-07 | -5.44342E-09 | 2.54185E-11 |
| 26 | 0 | 7.41141E-05 | -4.05428E-07 | -5.73462E-09 | 3.14641E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.5399 | mm | 0.0742 | printed | TABLE-US-00007 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 43.6322 | mm | 0.00927 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 60.1154 | mm | 0.24 | printed | TABLE-US-00007 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 77.6909 | mm | 0.0301 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 194.9318 | mm | 0.78 | printed | TABLE-US-00007 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 97.8393 | mm | 0.0975 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table at every position and real rays on the axis meet at the image
  plane.
