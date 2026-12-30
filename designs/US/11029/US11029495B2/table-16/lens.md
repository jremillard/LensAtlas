# Miniature camera lens, 5 elements, 7.48 mm

- lens: US11029495B2/table-16
- source: US11029495B2
- example: Table 16, TABLE-US-00016 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.48
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD. from the patent "Optical imaging lens
assembly". It has 5 elements and 10 aspheric surfaces. The focal length is 7.48 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: image heights up to 3.25.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.8307 | 0.9215 | 1.55 / 56.1 | element 1, asphere |
| 2 | 12.4942 | 0.1 | air | asphere |
| 3 | infinity | 0.1 | air | stop |
| 4 | 3.9660 | 0.4 | 1.67 / 20.4 | element 2, asphere |
| 5 | 1.8515 | 0.8823 | air | asphere |
| 6 | 4.0124 | 0.4 | 1.55 / 56.1 | element 3, asphere |
| 7 | 3.8144 | 1.249 | air | asphere |
| 8 | -8.5387 | 0.9167 | 1.65 / 23.5 | element 4, asphere |
| 9 | -3.1850 | 0.1 | air | asphere |
| 10 | -2.5899 | 0.4 | 1.54 / 55.8 | element 5, asphere |
| 11 | -173.6083 | 1.2126 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.0033 | 4.3842E-03 | -3.5289E-02 | 1.1149E-01 | -2.0532E-01 | 2.344E-01 | -1.6701E-01 | 7.2376E-02 | -1.742E-02 | 1.7848E-03 |
| 2 | -99 | -3.2127E-02 | 9.4E-02 | -1.9129E-01 | 3.6893E-01 | -5.0379E-01 | 4.4824E-01 | -2.4683E-01 | 7.6258E-02 | -1.011E-02 |
| 4 | 9.7933 | -9.9563E-02 | 7.2506E-02 | 9.2447E-02 | -4.3885E-01 | 7.8989E-01 | -8.5206E-01 | 5.4601E-01 | -1.8978E-01 | 2.6388E-02 |
| 5 | -0.1005 | -7.4918E-02 | 3.6579E-01 | -1.8733E+00 | 7.6322E+00 | -1.9517E+01 | 3.1167E+01 | -3.0215E+01 | 1.6266E+01 | -3.73E+00 |
| 6 | -11.046 | -1.3755E-02 | -2.7306E-02 | 1.4305E-01 | -2.4936E-01 | 2.7886E-01 | -2.0358E-01 | 9.3199E-02 | -2.4234E-02 | 2.7189E-03 |
| 7 | -0.0711 | -3.128E-02 | 3.1504E-02 | -4.3938E-02 | 1.0172E-01 | -1.3053E-01 | 9.9166E-02 | -4.5283E-02 | 1.1525E-02 | -1.2636E-03 |
| 8 | 17.6315 | 2.0641E-02 | -1.1447E-01 | 1.7935E-01 | -1.7915E-01 | 1.1335E-01 | -4.5372E-02 | 1.1232E-02 | -1.5758E-03 | 9.5894E-05 |
| 9 | -0.0504 | 1.2976E-01 | -2.8338E-01 | 2.6887E-01 | -1.4967E-01 | 5.2802E-02 | -1.2322E-02 | 1.9068E-03 | -1.8026E-04 | 7.8363E-06 |
| 10 | -0.1735 | 4.04E-02 | -1.7252E-01 | 1.852E-01 | -9.3089E-02 | 2.4879E-02 | -3.3788E-03 | 1.518E-04 | 1.1713E-05 | -1.1203E-06 |
| 11 | 99 | -1.3621E-01 | 1.2363E-01 | -7.6024E-02 | 3.2906E-02 | -9.8271E-03 | 1.9449E-03 | -2.4229E-04 | 1.7175E-05 | -5.2753E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.48 | mm | 0.125 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.535 for 1.54 / 55.8, 1.546 for 1.55 / 56.1,
  1.646 for 1.65 / 23.5, 1.667 for 1.67 / 20.4 the focal length is 7.485 mm and the rays meet; with
  the printed ones it is 7.365 mm. These finer indices are those of common plastics and glasses with
  the same Abbe number, our choice.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, none, 3, 4,
  5, 6, 7, 8, 9, 10.
