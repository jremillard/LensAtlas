# Miniature camera lens, 6 elements, 5.53 mm

- lens: US11573398B2/example-1
- source: US11573398B2
- example: Example 1, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.53
- f_number: not given
- half_field_deg: 40.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd. from the patent "Optical imaging lens
group". It has 6 elements and 12 aspheric surfaces. The focal length is 5.53 mm, with a half field
of 40.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 40.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.6269 | air | 0 in the patent, stop |
| 2 | 1.9379 | 0.9177 | 1.55 / 56.1 | 1 in the patent, element 1, asphere |
| 3 | 8.924 | 0.1064 | air | 2 in the patent, asphere |
| 4 | 11.1287 | 0.3 | 1.67 / 19.2 | 3 in the patent, element 2, asphere |
| 5 | 4.1871 | 0.37 | air | 4 in the patent, asphere |
| 6 | 32.6072 | 0.4056 | 1.55 / 56.1 | 5 in the patent, element 3, asphere |
| 7 | -3404.8439 | 0.3199 | air | 6 in the patent, asphere |
| 8 | 45.8271 | 0.37 | 1.67 / 20.4 | 7 in the patent, element 4, asphere |
| 9 | 28.0669 | 0.5173 | air | 8 in the patent, asphere |
| 10 | 16.3231 | 0.7882 | 1.55 / 56.1 | 9 in the patent, element 5, asphere |
| 11 | -2.2357 | 0.5037 | air | 10 in the patent, asphere |
| 12 | -1.3682 | 0.4995 | 1.54 / 55.9 | 11 in the patent, element 6, asphere |
| 13 | -32.056 | 0.6206 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.52 / 64.2 | 13 in the patent |
| 15 | infinity | 0.2862 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.003 | 1.5326E-03 | -8.5588E-03 | 3.2566E-02 | -6.4599E-02 | 7.574E-02 | -5.3991E-02 | 2.2849E-02 |
| 3 | -99 | -2.5363E-02 | 1.2089E-02 | 6.6068E-02 | -1.751E-01 | 2.2724E-01 | -1.7642E-01 | 8.1824E-02 |
| 4 | 60.8177 | -7.2632E-02 | 8.8957E-02 | -5.6239E-02 | 3.7385E-02 | -4.9016E-02 | 5.5429E-02 | -3.6044E-02 |
| 5 | 2.7436 | -3.237E-02 | 2.5938E-02 | 2.2243E-01 | -8.9022E-01 | 1.9293E+00 | -2.5512E+00 | 2.0249E+00 |
| 6 | 82.3359 | -6.0923E-02 | -2.8781E-02 | 2.6919E-01 | -1.0164E+00 | 2.125E+00 | -2.6991E+00 | 2.0581E+00 |
| 7 | 98 | -8.1241E-02 | 4.2987E-02 | -5.8281E-02 | 3.6326E-02 | 6.7611E-03 | -4.318E-02 | 4.308E-02 |
| 8 | -74.8105 | -1.2332E-01 | 8.2945E-02 | -1.0545E-01 | 1.1285E-01 | -9.2535E-02 | 5.3844E-02 | -2.0116E-02 |
| 9 | 0 | -1.1913E-01 | 7.7983E-02 | -8.3687E-02 | 7.6652E-02 | -5.0416E-02 | 2.2826E-02 | -6.5447E-03 |
| 10 | -73.9863 | -5.3717E-02 | -5.8393E-04 | 9.0888E-03 | -1.4563E-02 | 1.0089E-02 | -3.8505E-03 | 8.4586E-04 |
| 11 | -0.7945 | 6.7889E-03 | -1.4698E-02 | 1.621E-02 | -1.1033E-02 | 4.5705E-03 | -1.0882E-03 | 1.4634E-04 |
| 12 | -3.0434 | -4.3221E-02 | 2.0084E-02 | -5.5993E-03 | 1.5342E-03 | -3.1706E-04 | 4.1358E-05 | -3.2061E-06 |
| 13 | 59.0515 | 1.1088E-02 | -1.1226E-02 | 4.586E-03 | -1.2415E-03 | 2.1662E-04 | -2.4089E-05 | 1.6381E-06 |

| surface | A18 | A20 |
|---|---|---|
| 2 | -5.2708E-03 | 5.0345E-04 |
| 3 | -2.0882E-02 | 2.2553E-03 |
| 4 | 1.2293E-02 | -1.711E-03 |
| 5 | -8.8251E-01 | 1.6252E-01 |
| 6 | -8.6827E-01 | 1.5603E-01 |
| 7 | -1.989E-02 | 3.6763E-03 |
| 8 | 4.217E-03 | -3.757E-04 |
| 9 | 1.0549E-03 | -7.2602E-05 |
| 10 | -9.8107E-05 | 4.575E-06 |
| 11 | -1.0377E-05 | 3.0213E-07 |
| 12 | 1.3565E-07 | -2.4226E-09 |
| 13 | -6.1426E-08 | 9.642E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.53 | mm | 0.16 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Focal length: the table gives 5.406 mm and the patent prints 5.53. The indices are printed with
  two decimals only, which explains the difference; real rays focus sharply at the printed image
  plane. The tolerance of the expected value is wide enough for this.
