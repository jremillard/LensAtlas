# Camera lens, 5 elements, 16.276 mm

- lens: US12422649B2/table-22
- source: US12422649B2
- example: Table 22, TABLE-US-00022 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16.276
- half_field_deg: 15.6
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by NINGBO SUNNY AUTOMOTIVE OPTECH CO., LTD from the patent "Optical lens assembly and
imaging device including five lenses of −++−+, +++−+, −++−− or −+−+− refractive powers". It has 5
elements and 6 aspheric surfaces. The focal length is 16.276 mm, with a half field of 15.6 degrees.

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
- Half field: 15.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.0152 | 2.0876 | 1.63 / 57.56 | element 1, asphere |
| 2 | 5.2402 | 2.966 | air | asphere |
| 3 | 10.0321 | 3.4883 | 1.60 / 64.70 | element 2, asphere |
| 4 | -12.8979 | 0.1 | air | asphere |
| 5 | 8.4685 | 2.9937 | 1.61 / 40.95 | element 3 |
| 6 | -36.4575 | 2.6974 | 1.88 / 24.47 | element 4 |
| 7 | 5.5332 | 2.4196 | air |  |
| 8 | -15.2924 | 3.2239 | 1.70 / 32.30 | element 5, asphere |
| 9 | -9.6869 | 1 | air | asphere |
| 10 | infinity | 0.55 | 1.52 / 64.21 | filter or cover glass |
| 11 | infinity | 2.3764 | air |  |
| 12 | infinity | 0.5 | 1.52 / 64.21 | filter or cover glass |
| 13 | infinity | 0.125 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -0.1723 | -1.6573E-03 | -2.3491E-05 | 5.3021E-07 | -4.3832E-09 | 6.3671E-11 |
| 2 | -0.1911 | -3.0158E-03 | -3.4045E-05 | 1.3726E-06 | -1.7734E-08 | -3.5995E-10 |
| 3 | -42.3238 | 3.9503E-03 | -3.7269E-04 | 2.3639E-05 | -8.1263E-07 | 1.1885E-08 |
| 4 | 0.5336 | 4.2256E-04 | -1.262E-06 | 1.1565E-06 | -7.0687E-08 | 2.2078E-09 |
| 8 | 13.2218 | -4.6476E-04 | -1.4235E-05 | 3.6188E-06 | -5.1263E-07 | 2.7988E-08 |
| 9 | 2.6343 | -3.6322E-04 | -5.485E-06 | 6.0978E-07 | -4.0848E-08 | 1.4371E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.276 | mm | 0.0837 | printed | TABLE-US-00022 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.21 the focal length is
  16.2 mm and the rays meet; with the printed ones it is 16.2 mm. These finer indices are those of
  common plastics and glasses with the same Abbe number, our choice.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 4, 5, 6, 7,
  8, 9, 10, 11, 12, 13, 14.
