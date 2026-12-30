# Miniature camera lens, 7 elements, 1.313 mm

- lens: US12130498B2/table-4
- source: US12130498B2
- example: Table 4, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.313
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by NINGBO SUNNY AUTOMOTIVE OPTECH CO., LTD from the patent "Optical lens
assembly". It has 7 elements and 9 aspheric surfaces. The focal length is 1.313 mm.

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
- Field: not given.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.7000 | 0.95 | 1.80 / 46.8 | element 1 |
| 2 | 3.8000 | 2.4 | air |  |
| 3 | 79.6000 | 0.88 | 1.53 / 56.1 | element 2, asphere |
| 4 | 1.5000 | 1.87 | air | asphere |
| 5 | 14.3000 | 1.89 | 1.92 / 20.9 | element 3 |
| 6 | -7.4000 | 0.3 | air |  |
| 7 | -138.0000 | 0.87 | 1.53 / 56.1 | element 4, asphere |
| 8 | 179.0000 | 0.05 | air | asphere |
| 9 | infinity | 0.1 | air | stop |
| 10 | 4.9000 | 2.2 | 1.53 / 56.1 | element 5, asphere |
| 11 | -1.4000 | 0.55 | 1.64 / 23.5 | element 6, asphere |
| 12 | -14.5000 | 0.23 | air | asphere |
| 13 | 4.4500 | 1.8 | 1.54 / 56.1 | element 7, asphere |
| 14 | -4.0000 | 1.05 | air | asphere |
| 15 | infinity | 0.55 | 1.52 / 64.2 | filter or cover glass |
| 16 | infinity | 0.2 | air |  |
| 17 | infinity | 0.4 | 1.52 / 64.2 | filter or cover glass |
| 18 | infinity | 0.85 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 179.1446 | 7.0676E-05 | -2.3805E-04 | 1.9866E-05 | -6.9437E-07 | 8.868E-09 |
| 4 | -1.8771 | 1.4601E-02 | 6.9578E-04 | 1.7123E-04 | -2.1342E-04 | 2.6532E-05 |
| 7 | -1 | -8.726E-04 | 2.2247E-04 | -3.2305E-04 | -8.7352E-04 | 4.1854E-04 |
| 8 | -1 | 1.2141E-03 | -1.0519E-03 | -3.5935E-03 | -1.7815E-03 | 2.1556E-03 |
| 10 | 2.7997 | 6.4386E-03 | 1.6123E-03 | 4.2961E-03 | -1.954E-02 | 1.4457E-02 |
| 11 | -1.8956 | -7.5662E-02 | -4.3816E-03 | -3.57E-02 | 1.7567E-02 | -4.0711E-03 |
| 12 | -2.2717 | -8.5874E-03 | 1.957E-04 | 5.615E-04 | 5.7667E-05 | -3.0692E-05 |
| 13 | -12.6688 | 1.3673E-03 | 2.0909E-03 | 1.0321E-04 | -1.0782E-05 | -1.119E-06 |
| 14 | -0.5284 | 9.3275E-03 | 1.2388E-03 | 6.2593E-04 | -1.2209E-04 | 2.484E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.313 | mm | 0.0339 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.535 for 1.53 / 56.1,
  1.544 for 1.54 / 56.1, 1.639 for 1.64 / 23.5, 1.923 for 1.92 / 20.9 the focal length is 1.316 mm
  and the rays meet; with the printed ones it is 1.345 mm. These finer indices are those of common
  plastics and glasses with the same Abbe number, our choice.
- The conic constants of the table are 1 + K in the formula used here: 1 is taken off. Only so do
  the rays meet.
