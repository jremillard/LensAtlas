# Miniature camera lens, 10 elements, 7.29 mm

- lens: US12124008B2/table-13
- source: US12124008B2
- example: Table 13, TABLE-US-00013 in text.md
- type: miniature camera lens
- elements: 10
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.29
- half_field_deg: 40.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICS CO., LTD. from the patent "Optical imaging lens
assembly". It has 10 elements and 19 aspheric surfaces. The focal length is 7.29 mm, with a half
field of 40.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.7534 behind surface 1, as printed in the patent.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 40.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.5681 | 0.9098 | 1.55 / 56.1 | element 1, asphere |
| 2 | 9.0273 | 0.0972 | air | asphere |
| 3 | 18.3766 | 0.3104 | 1.67 / 20.4 | element 2, asphere |
| 4 | 20.7662 | 0.04 | air | asphere |
| 5 | 8.8948 | 0.28 | 1.68 / 19.2 | element 3, asphere |
| 6 | 5.1978 | 0.3926 | air | asphere |
| 7 | -200.0000 | 0.5589 | 1.55 / 56.1 | element 4, asphere |
| 8 | -8.3398 | 0.1719 | air | asphere |
| 9 | -7.4377 | 0.34 | 1.67 / 20.4 | element 5, asphere |
| 10 | -46.4477 | 0.1531 | air | asphere |
| 11 | 38.1704 | 0.36 | 1.65 / 23.5 | element 6, asphere |
| 12 | -124.8113 | 0.1522 | air | asphere |
| 13 | -6.4577 | 0.36 | 1.65 / 23.5 | element 7, conic |
| 14 | -6.1725 | 0.1015 | air | asphere |
| 15 | -23.5403 | 0.36 | 1.65 / 23.5 | element 8, asphere |
| 16 | -20.0248 | 0.4812 | air | asphere |
| 17 | 8.6784 | 0.6583 | 1.55 / 56.1 | element 9, asphere |
| 18 | -66.5820 | 1.0551 | air | asphere |
| 19 | -17.2303 | 0.6149 | 1.54 / 55.7 | element 10, asphere |
| 20 | 3.4199 | 0.5754 | air | asphere |
| 21 | infinity | 0.21 | 1.52 / 64.2 | filter or cover glass |
| 22 | infinity | 0.3151 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -1.2854 | 1.0008E-02 | 2.8406E-04 | 8.2885E-04 | -9.9149E-04 | 7.8517E-04 | -3.8351E-04 | 1.106E-04 | -1.7048E-05 | 1.0379E-06 |
| 2 | -2.2244 | -4.7193E-03 | 1.3077E-03 | -2.8285E-04 | 1.1896E-03 | -1.34E-03 | 6.7322E-04 | -1.3657E-04 | -2.3437E-06 | 3.0519E-06 |
| 3 | 89.9769 | 1.4873E-03 | 1.0066E-03 | -3.0115E-03 | 6.3725E-03 | -6.8981E-03 | 4.113E-03 | -1.3568E-03 | 2.2439E-04 | -1.3698E-05 |
| 4 | 82.8348 | 1.2162E-02 | -1.3021E-02 | 9.9048E-03 | -2.9384E-04 | -8.6741E-03 | 8.8347E-03 | -4.0546E-03 | 8.9894E-04 | -7.6633E-05 |
| 5 | 6.1763 | -8.1763E-03 | -7.1655E-03 | 6.3183E-03 | 6.9463E-03 | -1.625E-02 | 1.386E-02 | -6.0644E-03 | 1.3386E-03 | -1.1697E-04 |
| 6 | -2.0642 | -8.5996E-03 | 2.0741E-03 | 7.1036E-03 | -1.1002E-02 | 1.2698E-02 | -9.1907E-03 | 4.1579E-03 | -1.0505E-03 | 1.134E-04 |
| 7 | 95.7783 | -8.8364E-03 | -3.4145E-03 | -1.891E-04 | 8.2207E-04 | -1.2674E-03 | 1.2409E-03 | -6.1946E-04 | 1.8257E-04 | -2.5199E-05 |
| 8 | 1.021 | -7.0165E-03 | -1.3682E-02 | 9.895E-03 | -7.526E-03 | 3.9132E-03 | -1.3578E-03 | 4.1809E-04 | -1.0245E-04 | 9.7213E-06 |
| 9 | -4.4633 | -1.6132E-02 | -2.154E-02 | 1.9515E-02 | -1.7486E-02 | 1.2878E-02 | -7.4676E-03 | 3.0811E-03 | -7.6279E-04 | 8.1259E-05 |
| 10 | 36.5593 | -2.7294E-02 | 3.2352E-03 | -1.7026E-02 | 2.2743E-02 | -1.755E-02 | 8.2038E-03 | -2.2981E-03 | 3.5632E-04 | -2.3298E-05 |
| 11 | 90 | -5.1006E-02 | 3.1606E-02 | -4.33E-02 | 3.97E-02 | -2.4309E-02 | 9.9538E-03 | -2.7317E-03 | 4.9794E-04 | -5.549E-05 |
| 12 | 90 | -4.2822E-02 | 2.3511E-02 | -2.3048E-02 | 1.6324E-02 | -7.5977E-03 | 2.3747E-03 | -4.8684E-04 | 6.2919E-05 | -4.751E-06 |
| 13 | 2.7051 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 14 | -3.0592 | 5.5764E-03 | -1.1179E-02 | 8.2641E-03 | -2.6738E-03 | 3.5138E-04 | 1.3947E-05 | -9.9952E-06 | 1.1475E-06 | -4.5449E-08 |
| 15 | 42.2529 | 5.9238E-03 | -1.2127E-02 | 6.5254E-03 | -1.5644E-03 | 1.254E-04 | 1.7465E-05 | -4.6931E-06 | 3.8579E-07 | -1.1431E-08 |
| 16 | 38.918 | 2.5276E-03 | -4.6327E-03 | 2.024E-03 | -3.5603E-04 | -2.0619E-06 | 1.0335E-05 | -1.6027E-06 | 1.0481E-07 | -2.6218E-09 |
| 17 | 3.9985 | -1.3911E-02 | -1.0528E-03 | -7.4276E-05 | 3.4655E-04 | -1.5775E-04 | 3.9386E-05 | -6.4769E-06 | 7.13E-07 | -4.9627E-08 |
| 18 | 82.2359 | -5.4862E-03 | -2.0998E-04 | -5.6379E-04 | 2.8942E-04 | -5.8953E-05 | 6.3799E-06 | -3.8493E-07 | 1.2235E-08 | -1.5992E-10 |
| 19 | 4.2098 | -5.7737E-02 | 2.1049E-02 | -5.8323E-03 | 1.1346E-03 | -1.3956E-04 | 9.8276E-06 | -2.2905E-07 | -2.4075E-08 | 2.7388E-09 |
| 20 | -12.301 | -2.9923E-02 | 1.0778E-02 | -2.8991E-03 | 5.7134E-04 | -8.273E-05 | 8.8289E-06 | -6.9434E-07 | 3.9986E-08 | -1.6606E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.29 | mm | 0.128 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.535 for 1.54 / 55.7,
  1.546 for 1.55 / 56.1, 1.646 for 1.65 / 23.5, 1.667 for 1.67 / 20.4, 1.678 for 1.68 / 19.2 the
  focal length is 7.283 mm and the rays meet; with the printed ones it is 7.172 mm. These finer
  indices are those of common plastics and glasses with the same Abbe number, our choice.
