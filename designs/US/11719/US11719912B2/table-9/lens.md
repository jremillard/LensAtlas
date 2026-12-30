# Wide-angle lens, 6 elements, 2.11 mm

- lens: US11719912B2/table-9
- source: US11719912B2
- example: Table 9, TABLE-US-00009 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.11
- half_field_deg: 65
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Zhejiang Sunny Optical Co., Ltd from the patent "Optical imaging system". It
has 6 elements and 12 aspheric surfaces. The focal length is 2.11 mm, with a half field of 65
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 65 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -29.8474 | 0.7678 | 1.54 / 55.9 | element 1, asphere |
| 2 | 1.7204 | 1.3253 | air | asphere |
| 3 | 6.6514 | 1.4054 | 1.67 / 20.3 | element 2, asphere |
| 4 | 74.4729 | 0.1951 | air | asphere |
| 5 | infinity | -0.0906 | air | stop |
| 6 | 1.9811 | 0.8113 | 1.55 / 56.1 | element 3, asphere |
| 7 | -4.5570 | 0.1532 | air | asphere |
| 8 | -7.6840 | 0.38 | 1.67 / 20.3 | element 4, asphere |
| 9 | 2.9209 | 0.0453 | air | asphere |
| 10 | 2.8259 | 0.8741 | 1.55 / 56.1 | element 5, asphere |
| 11 | -1.9644 | 0.7913 | air | asphere |
| 12 | -175.8274 | 0.8198 | 1.54 / 55.9 | element 6, asphere |
| 13 | 2.0339 | 0.4118 | air | asphere |
| 14 | infinity | 0.21 | 1.52 / 64.2 | filter or cover glass |
| 15 | infinity | 0.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 46.1516 | 3.611E-02 | -1.2315E-02 | 3.1387E-03 | -5.3966E-04 | 5.6862E-05 | -3.3147E-06 | 8.2021E-08 |
| 2 | -0.2492 | 6.6864E-02 | -9.4516E-04 | 6.7756E-03 | -2.1705E-02 | 2.5517E-02 | -1.1314E-02 | 1.5572E-03 |
| 3 | 1.7564 | -1.9975E-02 | -1.8568E-02 | 3.6218E-02 | -5.6964E-02 | 4.591E-02 | -2.0065E-02 | 3.8054E-03 |
| 4 | 80 | -5.1531E-02 | -5.2052E-02 | 5.8662E-01 | -1.9086E+00 | 3.2361E+00 | -2.7359E+00 | 9.198E-01 |
| 6 | 1.3132 | -5.7759E-02 | 3.2832E-02 | 1.1044E-01 | -4.9721E-01 | 8.2796E-01 | -6.2393E-01 | 1.8739E-01 |
| 7 | -19.7462 | -1.6889E-01 | -1.2533E-01 | 8.2553E-01 | -2.3324E+00 | 3.6433E+00 | -2.8512E+00 | 9.0537E-01 |
| 8 | -51.7327 | -3.0909E-01 | -5.2315E-02 | 5.6031E-01 | -1.4056E+00 | 2.0667E+00 | -1.4874E+00 | 4.1403E-01 |
| 9 | -53.8462 | 1.7988E-02 | -4.2907E-01 | 1.0901E+00 | -1.4867E+00 | 1.212E+00 | -5.3139E-01 | 9.4683E-02 |
| 10 | -37.2614 | 3.9639E-02 | -2.6837E-01 | 4.3378E-01 | -4.0367E-01 | 1.8756E-01 | -1.8014E-02 | -8.1989E-03 |
| 11 | -0.2164 | 3.6712E-03 | -1.75E-02 | 2.8532E-02 | -2.274E-02 | -2.5228E-04 | 9.7286E-03 | -3.0324E-03 |
| 12 | 70 | -1.2147E-01 | 2.3649E-02 | 1.3654E-02 | -1.607E-02 | 9.25E-03 | -2.5543E-03 | 2.6323E-04 |
| 13 | -3.3264 | -1.096E-01 | 5.8028E-02 | -2.6274E-02 | 8.5179E-03 | -1.7989E-03 | 2.1325E-04 | -1.0735E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.11 | mm | 0.0557 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 65 deg | 2.4 | mm | 0.048 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.544 for 1.54 / 55.9,
  1.546 for 1.55 / 56.1, 1.667 for 1.67 / 20.3 the focal length is 2.109 mm and the rays meet; with
  the printed ones it is 2.062 mm. These finer indices are those of common plastics and glasses with
  the same Abbe number, our choice.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, none,
  5, 6, 7, 8, 9, 10, 11, 12, 13, 14.
