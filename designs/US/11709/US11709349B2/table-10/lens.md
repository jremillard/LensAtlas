# Miniature camera lens, 6 elements, 6.17 mm

- lens: US11709349B2/table-10
- source: US11709349B2
- example: Table 10, TABLE-US-00010 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.17
- half_field_deg: 23.3
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Zhejiang Sunny Optical Co., Ltd. from the patent "Optical imaging lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 6.17 mm, with a half
field of 4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.562 behind surface 1, as printed in the patent.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 23.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.5847 | 0.8908 | 1.55 / 56.1 | element 1, asphere |
| 2 | -8.1910 | 0.057 | air | asphere |
| 3 | 25.1988 | 0.2418 | 1.67 / 20.4 | element 2, asphere |
| 4 | 3.1558 | 0.4564 | air | asphere |
| 5 | 30.6418 | 0.24 | 1.55 / 56.1 | element 3, asphere |
| 6 | 4.9828 | 0.5315 | air | asphere |
| 7 | -9.2370 | 0.4105 | 1.65 / 23.5 | element 4, asphere |
| 8 | -3.7595 | 0.0832 | air | asphere |
| 9 | -2.3068 | 0.2336 | 1.55 / 56.1 | element 5, asphere |
| 10 | -43.2184 | 0.826 | air | asphere |
| 11 | -5.5591 | 0.8369 | 1.55 / 56.1 | element 6, asphere |
| 12 | -5.7384 | 0.2735 | air | asphere |
| 13 | infinity | 0.11 | 1.52 / 64.2 | filter or cover glass |
| 14 | infinity | 0.4165 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.0629 | -8.26E-03 | -7.23E-03 | 1.865E-02 | -7.154E-02 | 1.3834E-01 | -1.5986E-01 | 1.0853E-01 | -4.0270E-02 | 6.358E-03 |
| 2 | -0.9358 | 3.8506E-02 | -1.976E-02 | 4.227E-02 | -1.0074E-01 | 1.5118E-01 | -1.4841E-01 | 9.8168E-02 | -3.966E-02 | 7.44E-03 |
| 3 | 99 | 3.8733E-02 | 2.4105E-02 | -1.825E-02 | 4.6095E-02 | -1.8342E-01 | 3.1543E-01 | -2.758E-01 | 1.2181E-01 | -2.139E-02 |
| 4 | 5.5473 | 2.1464E-02 | 7.1804E-02 | -1.2249E-01 | 5.5432E-01 | -1.5938E+00 | 2.6295E+00 | -2.4974E+00 | 1.2361E+00 | -2.4367E-01 |
| 5 | -21.7054 | 7.0721E-02 | 4.1158E-02 | 5.0016E-01 | -2.515E+00 | 7.4701E+00 | -1.3451E+01 | 1.4596E+01 | -8.7722E+00 | 2.2617E+00 |
| 6 | -10.6681 | 6.305E-03 | 9.4084E-02 | -3.5465E-01 | 1.9084E+00 | -6.4284E+00 | 1.3364E+01 | -1.6528E+01 | 1.1211E+01 | -3.196E+00 |
| 7 | 81.403 | -2.0482E-01 | -2.4814E-01 | 9.4713E-01 | -5.3329E+00 | 1.6104E+01 | -2.9998E+01 | 3.3258E+01 | -2.0584E+01 | 5.5986E+00 |
| 8 | 7.3825 | -1.4742E-01 | -9.159E-02 | 4.8681E-01 | -1.8368E+00 | 4.3864E+00 | -6.6431E+00 | 6.0187E+00 | -2.9582E+00 | 6.1108E-01 |
| 9 | 3.1288 | -7.63E-03 | 5.4016E-02 | 2.0964E-01 | -7.4217E-01 | 1.4996E+00 | -2.2486E+00 | 2.135E+00 | -1.0883E+00 | 2.2507E-01 |
| 10 | 99 | 2.9443E-02 | 3.079E-03 | 3.3628E-02 | -1.1276E-01 | 1.2086E-01 | -6.821E-02 | 2.1891E-02 | -3.78E-03 | 2.73E-04 |
| 11 | -76.6456 | -4.487E-02 | 1.6698E-02 | -4.24E-03 | 1.839E-03 | -5.7E-04 | 7.36E-05 | 1.06E-06 | -1.1E-06 | 7.17E-08 |
| 12 | -58.7405 | -4.204E-02 | -4.76E-03 | 4.146E-03 | -1.29E-03 | 5.32E-05 | 7.91E-05 | -2.6E-05 | 3.88E-06 | -2.2E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.17 | mm | 0.0901 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.546 for 1.55 / 56.1,
  1.667 for 1.67 / 20.4 the focal length is 6.173 mm and the rays meet; with the printed ones it is
  6.089 mm. These finer indices are those of common plastics and glasses with the same Abbe number,
  our choice.
- The patent prints A18 of surface 1 as -1.0270E-02. This is a misprint, -4.0270E-02 is used here:
  the value that makes the rays on the axis meet is -0.04027, the first digit was misread. With the
  printed one they miss each other by 2 mm at f/3, with this one by less than 1 micrometer.
