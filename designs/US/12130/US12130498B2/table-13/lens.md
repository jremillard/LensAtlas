# Wide-angle lens, 7 elements, 1.427 mm

- lens: US12130498B2/table-13
- source: US12130498B2
- example: Table 13, TABLE-US-00013 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.427
- half_field_deg: 98
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by NINGBO SUNNY AUTOMOTIVE OPTECH CO., LTD from the patent "Optical lens
assembly". It has 7 elements and 9 aspheric surfaces. The focal length is 1.427 mm, with a half
field of 98 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 98 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.6500 | 1.96 | 1.77 / 49.6 | element 1 |
| 2 | 4.0000 | 1.8 | air |  |
| 3 | 56.5000 | 0.79 | 1.51 / 57.0 | element 2, asphere |
| 4 | 1.4000 | 1.97 | air | asphere |
| 5 | 10.9000 | 1.6 | 1.92 / 20.9 | element 3 |
| 6 | -8.2000 | 0.1 | air |  |
| 7 | 10.0000 | 0.66 | 1.51 / 57.0 | element 4, asphere |
| 8 | 7.9500 | 0.16 | air | asphere |
| 9 | infinity | 0.13 | air | stop |
| 10 | 4.4000 | 1.93 | 1.54 / 56.1 | element 5, asphere |
| 11 | -1.6000 | 0.55 | 1.64 / 23.5 | element 6, asphere |
| 12 | -18.4000 | 0.1 | air | asphere |
| 13 | 4.0000 | 1.66 | 1.54 / 56.1 | element 7, asphere |
| 14 | -3.7000 | 1.05 | air | asphere |
| 15 | infinity | 0.55 | 1.52 / 64.2 | filter or cover glass |
| 16 | infinity | 0.23 | air |  |
| 17 | infinity | 0.4 | 1.52 / 64.2 | filter or cover glass |
| 18 | infinity | 0.8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 137.589 | 1.3885E-04 | -2.3259E-04 | 2.0786E-05 | -7.6459E-07 | 8.7305E-09 |
| 4 | -0.8499 | 1.6926E-02 | -7.6301E-07 | 1.7165E-04 | -1.0212E-04 | 4.591E-06 |
| 7 | -1528.485 | 5.5944E-04 | -3.0745E-03 | -5.9357E-03 | -4.3465E-04 | 1.6975E-03 |
| 8 | -183.0386 | -3.643E-03 | -1.1418E-02 | -2.3543E-03 | 8.943E-04 | 2.2689E-03 |
| 10 | 2.8083 | 3.3667E-03 | -4.0108E-03 | 1.195E-02 | -1.3348E-02 | 7.2063E-03 |
| 11 | -0.5398 | -7.5513E-02 | -2.4946E-02 | -4.4146E-02 | 2.0364E-02 | -3.763E-03 |
| 12 | 15.5885 | -7.9703E-03 | 2.9094E-04 | 6.8125E-04 | 6.7224E-05 | -2.445E-06 |
| 13 | -12.3284 | 3.79E-04 | 1.793E-03 | 6.2578E-05 | -1.1332E-05 | 1.189E-06 |
| 14 | 0.779 | 7.6064E-03 | 9.0114E-04 | 6.038E-04 | -1.2085E-04 | 1.7389E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.427 | mm | 0.0373 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.535 for 1.54 / 56.1,
  1.644 for 1.64 / 23.5, 1.923 for 1.92 / 20.9 the focal length is 1.422 mm and the rays meet; with
  the printed ones it is 1.392 mm. These finer indices are those of common plastics and glasses with
  the same Abbe number, our choice.
