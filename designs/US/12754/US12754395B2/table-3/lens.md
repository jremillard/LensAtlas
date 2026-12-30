# Camera lens, 6 elements, 11.8 mm

- lens: US12754395B2/table-3
- source: US12754395B2
- example: Table 3, TABLE-US-00003 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 11.8
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging system". It
has 6 elements and 10 aspheric surfaces. The focal length is 11.8 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: image heights up to 2.14.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.2374 | 0.9686 | 1.535 / 55.7 | element 1, asphere |
| 2 | 12.9695 | 0.8275 | air | asphere |
| 3 | -5.5467 | 1.5 | 1.535 / 55.7 | element 2, asphere |
| 4 | -6.2484 | 0.4032 | air | asphere |
| 5 | 6.0019 | 0.6623 | 1.535 / 55.7 | element 3, asphere |
| 6 | -5.0664 | 0.1 | air | asphere |
| 7 | -5.0564 | 1.3198 | 1.847 / 23.8 | element 4 |
| 8 | -16.1505 | 0.5186 | air |  |
| 9 | -4.3212 | 1.0653 | 1.661 / 20.4 | element 5, asphere |
| 10 | -3.7149 | 0.7537 | air | asphere |
| 11 | -5.7610 | 1.3189 | 1.535 / 55.7 | element 6, asphere |
| 12 | 6.6345 | 1.9842 | air | asphere |
| 13 | infinity | 0.11 | 1.517 / 64.2 | filter or cover glass |
| 14 | infinity | 1.7944 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.353382 | -7.93217E-04 | -1.2297E-04 | -2.4E-05 | -7E-06 | -3.18776E-07 | -1.18015E-07 | -2.91933E-08 | -5.54449E-09 | 0 |
| 2 | -17.1322 | -1.07763E-03 | -1.65821E-04 | -5.7E-05 | -1.8E-05 | -2.94051E-07 | -3.00018E-07 | -1.52484E-07 | 0 | 0 |
| 3 | -0.929856 | 5.16129E-04 | -8.8E-05 | -3.6E-05 | -2.1E-05 | -3.38616E-07 | 3.5046E-08 | 2.91671E-09 | -2.31024E-08 | -2.14737E-08 |
| 4 | 0.967621 | -1.68969E-04 | -4.4E-05 | -1.3E-05 | -6E-06 | -1.83511E-08 | 1.65326E-08 | 5.24786E-09 | -5.09835E-09 | -6.3686E-09 |
| 5 | -2.11701 | -6.71369E-04 | -3.6E-05 | 3.1E-05 | 1.3E-05 | 3.31741E-07 | -2.4946E-08 | -7.75734E-09 | 3.64199E-08 | 4.45191E-08 |
| 6 | -0.872503 | 1.09383E-03 | -6.5E-05 | 6.4E-05 | 7E-06 | -1E-06 | 2.28963E-07 | 2.93784E-07 | 1.13733E-07 | 4.02892E-09 |
| 9 | -7.57229 | 4.53908E-03 | -2.94497E-04 | -1.75234E-04 | 3.6E-05 | 1.2E-05 | 3E-06 | -1.80589E-07 | -2.75508E-07 | -9.19668E-09 |
| 10 | -5.12786 | 1.85288E-03 | -1.28095E-03 | -1.01758E-04 | 9.8E-05 | -2E-06 | 1E-06 | 1E-06 | 7.15708E-08 | -7.85126E-08 |
| 11 | 3.40293 | -1.94765E-02 | -1.90047E-03 | 5.62572E-04 | 5.7E-05 | 1.8E-05 | 6E-06 | -1E-06 | 1E-06 | -4.86333E-07 |
| 12 | 10.6844 | -3.0051E-02 | 2.51932E-03 | -3.71327E-04 | -3.45786E-06 | 1.51634E-06 | -4.54979E-07 | -9.78721E-09 | -3.781E-08 | -6.28419E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 11.8 | mm | 0.0472 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
