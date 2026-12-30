# Zoom lens, 18 elements, 12.4019 to 23.9981 mm

- lens: US11789248B2/table-4
- source: US11789248B2
- example: TABLE-US-00004 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 12.4019 to 23.9981
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by TAMRON CO., LTD. from the patent "Zoom lens and imaging apparatus". It has 18
elements and 5 aspheric surfaces. The focal length is 12.4019 to 23.9981 mm. The table gives 2
positions.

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
- Field: not given.
- Image plane at the printed distance, the last thickness.

| position | focal length | d2 | d11 | d27 | d29 |
|---|---|---|---|---|---|
| 1 | 12.4019 | 1.0113 | 41.5282 | 2.2958 | 4.6503 |
| 2 | 23.9981 | 16.3446 | 14.7448 | 3.1451 | 13.948 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 58.0348 | 5.5629 | 1.69680 / 55.46 | element 1 |
| 2 | 159.1627 | d2 | air |  |
| 3 | 117.9825 | 1.5 | 1.90043 / 37.37 | element 2 |
| 4 | 16.0000 | 6.3446 | air |  |
| 5 | 132.0846 | 1.5 | 1.72903 / 54.04 | element 3, asphere |
| 6 | 23.9921 | 4.7084 | air | asphere |
| 7 | -69.3348 | 6.3799 | 1.67270 / 32.10 | element 4 |
| 8 | -15.8218 | 1.1 | 1.88300 / 40.80 | element 5 |
| 9 | -110.3309 | 0.2 | air |  |
| 10 | 77.9296 | 4.9637 | 1.73800 / 32.33 | element 6 |
| 11 | -40.9345 | d11 | air |  |
| 12 | infinity | 1.2 | air | stop |
| 13 | 18.6945 | 0.15 | 1.53610 / 41.21 | element 7, asphere |
| 14 | 19.4342 | 4.2435 | 1.74320 / 49.34 | element 8 |
| 15 | 7385.2784 | 0.3382 | air |  |
| 16 | 48.3712 | 0.8 | 1.48749 / 70.44 | element 9 |
| 17 | 20.3795 | 3 | air |  |
| 18 | 34.7731 | 1 | 1.90366 / 31.31 | element 10 |
| 19 | 11.5994 | 5.3297 | 1.61800 / 63.39 | element 11 |
| 20 | -108.4899 | 1 | air |  |
| 21 | 522.6466 | 0.8 | 1.85478 / 24.80 | element 12 |
| 22 | 16.0246 | 2.8783 | 1.92286 / 20.88 | element 13 |
| 23 | 50.2088 | 1.0372 | air |  |
| 24 | 52.8829 | 0.8 | 1.87070 / 40.73 | element 14 |
| 25 | 20.8928 | 0.2 | air |  |
| 26 | 14.8942 | 4.559 | 1.49710 / 81.56 | element 15, asphere |
| 27 | -21.5411 | d27 | air | asphere |
| 28 | 68.0850 | 0.8 | 1.88300 / 40.80 | element 16 |
| 29 | 18.7473 | d29 | air |  |
| 30 | 271.6266 | 3.8186 | 1.92119 / 23.96 | element 17 |
| 31 | -46.5626 | 0.2 | air |  |
| 32 | -75.8071 | 1.1 | 1.88300 / 40.80 | element 18 |
| 33 | infinity | 14 | air |  |
| 34 | infinity | 2 | 1.51680 / 64.20 | prism, filter or cover glass |
| 35 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 5 | 0 | 2.03159E-05 | -2.39919E-08 | 7.97194E-11 | 3.47173E-13 | 6.46836E-18 |
| 6 | -2.0162 | 1.88379E-05 | 1.139E-08 | -7.93994E-10 | 5.97517E-12 | -1.50433E-14 |
| 13 | -0.469 | -8.62573E-06 | -3.36271E-08 | 2.57615E-10 | -2.86313E-12 | 1.06641E-14 |
| 26 | -1.948 | 6.93843E-06 | -3.58398E-08 | -1.52748E-09 | 4.49958E-12 | 2.74031E-13 |
| 27 | -0.108 | 4.30106E-06 | 2.14973E-08 | -5.45269E-09 | 5.18311E-11 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.4019 | mm | 0.0496 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1 | mm | 0.0706 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 23.9981 | mm | 0.096 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1 | mm | 0.0545 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table at every position and real rays on the axis meet at the image
  plane.
- The patent prints other settings, for example for a near object, in a further table. They were not
  read.
