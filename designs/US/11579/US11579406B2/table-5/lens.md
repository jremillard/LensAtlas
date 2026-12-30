# Miniature camera lens, 8 elements, 6.62 mm, f/1.72

- lens: US11579406B2/table-5
- source: US11579406B2
- example: Table 5, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.62
- f_number: 1.72
- half_field_deg: 40.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd. from the patent "Optical imaging lens
assembly". It has 8 elements and 16 aspheric surfaces. The focal length is 6.62 mm at f/1.72, with a
half field of 40.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.7487 behind surface 1, as printed in the patent.
- F-number 1.72 (focal length divided by entrance pupil diameter).
- Half field: 40.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.6870 | 0.7633 | 1.55 / 56.1 | element 1, asphere |
| 2 | 6.8056 | 0.0565 | air | asphere |
| 3 | 6.6703 | 0.4175 | 1.55 / 56.1 | element 2, asphere |
| 4 | 12.8015 | 0.0652 | air | asphere |
| 5 | 13.7035 | 0.24 | 1.67 / 19.2 | element 3, asphere |
| 6 | 5.9145 | 0.2876 | air | asphere |
| 7 | 10.7332 | 0.2681 | 1.65 / 23.5 | element 4, asphere |
| 8 | 8.9476 | 0.3128 | air | asphere |
| 9 | -54.7636 | 0.5902 | 1.55 / 56.1 | element 5, asphere |
| 10 | -15.1791 | 0.6605 | air | asphere |
| 11 | 4.6741 | 0.4018 | 1.67 / 20.4 | element 6, asphere |
| 12 | 4.1953 | 0.5034 | air | asphere |
| 13 | 9.0141 | 0.5896 | 1.55 / 56.1 | element 7, asphere |
| 14 | -5.7623 | 0.9519 | air | asphere |
| 15 | -5.4496 | 0.6015 | 1.54 / 55.9 | element 8, asphere |
| 16 | 4.2045 | 0.3 | air | asphere |
| 17 | infinity | 0.21 | 1.52 / 64.2 | filter or cover glass |
| 18 | infinity | 0.5808 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 | A22 | A24 | A26 | A28 | A30 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.3684 | -3.5933E-03 | 7.856E-04 | -1.9152E-03 | 1.4004E-03 | -6.237E-04 | 1.4136E-04 | -1.3285E-05 | -1.7401E-08 | -3.8214E-09 | 0 | 0 | 0 | 0 | 0 |
| 2 | 0 | 7.6946E-03 | -1.9602E-02 | 2.4071E-02 | -2.1506E-02 | 1.3623E-02 | -5.8053E-03 | 1.5797E-03 | -2.4584E-04 | 1.6429E-05 | 0 | 0 | 0 | 0 | 0 |
| 3 | 0 | 1.2535E-02 | -2.488E-02 | 2.879E-02 | -2.5515E-02 | 1.6175E-02 | -6.9199E-03 | 1.8895E-03 | -2.9507E-04 | 1.9877E-05 | 0 | 0 | 0 | 0 | 0 |
| 4 | 4.3502 | 9.0542E-04 | -4.0928E-02 | 5.2674E-02 | -3.612E-02 | 1.4889E-02 | -3.769E-03 | 5.7967E-04 | -5.1924E-05 | 2.2516E-06 | 0 | 0 | 0 | 0 | 0 |
| 5 | 50.2043 | 4.7103E-04 | -4.3526E-02 | 7.0676E-02 | -5.6788E-02 | 2.8044E-02 | -8.9146E-03 | 1.8158E-03 | -2.1702E-04 | 1.1165E-05 | 0 | 0 | 0 | 0 | 0 |
| 6 | 4.7169 | 6.2763E-03 | -1.8242E-02 | 3.092E-02 | -2.2907E-02 | 7.343E-03 | 7.2138E-04 | -1.3738E-03 | 4.2021E-04 | -4.1938E-05 | 0 | 0 | 0 | 0 | 0 |
| 7 | -1.6571 | -8.1111E-03 | -7.0185E-03 | -5.3729E-03 | 1.9239E-02 | -2.3935E-02 | 1.6819E-02 | -6.8931E-03 | 1.5529E-03 | -1.4674E-04 | 0 | 0 | 0 | 0 | 0 |
| 8 | 8.1221 | -1.0236E-02 | -5.3761E-04 | -1.0967E-02 | 1.9776E-02 | -1.9025E-02 | 1.145E-02 | -4.2303E-03 | 8.9981E-04 | -8.4152E-05 | 0 | 0 | 0 | 0 | 0 |
| 9 | 99 | -1.89E-02 | 2.8565E-03 | -6.4025E-03 | 3.0335E-03 | -8.1475E-04 | 4.056E-04 | -3.7758E-04 | 1.5619E-04 | -2.0336E-05 | 0 | 0 | 0 | 0 | 0 |
| 10 | 0 | -2.573E-02 | 9.0709E-03 | -1.2963E-02 | 1.2391E-02 | -8.6829E-03 | 4.0048E-03 | -1.1362E-03 | 1.7928E-04 | -1.1919E-05 | 0 | 0 | 0 | 0 | 0 |
| 11 | 0 | -4.3165E-02 | 1.0265E-02 | -2.4863E-03 | 5.8454E-04 | -3.0228E-04 | 1.0874E-04 | -2.1159E-05 | 2.1114E-06 | -8.4321E-08 | 0 | 0 | 0 | 0 | 0 |
| 12 | -15.3878 | -1.9984E-02 | -2.1928E-03 | 3.3981E-03 | -1.3858E-03 | 2.6224E-04 | -2.1883E-05 | -6.8775E-08 | 1.343E-07 | -6.4004E-09 | 0 | 0 | 0 | 0 | 0 |
| 13 | 0 | 1.2277E-02 | -8.7361E-03 | 2.3986E-03 | -5.2361E-04 | 6.8329E-05 | -5.9156E-06 | 4.3289E-07 | -2.3488E-08 | 5.7223E-10 | 0 | 0 | 0 | 0 | 0 |
| 14 | 0 | 3.63E-02 | -7.7634E-03 | 1.0148E-03 | -1.5566E-04 | 1.4875E-05 | -2.1749E-08 | -1.0319E-07 | 6.9883E-09 | -1.464E-10 | 0 | 0 | 0 | 0 | 0 |
| 15 | 0 | -1.2831E-02 | -2.2499E-03 | 2.8339E-03 | -1.1493E-03 | 2.9053E-04 | -4.8796E-05 | 5.645E-06 | -4.6123E-07 | 2.6927E-08 | -1.1195E-09 | 3.2446E-11 | -6.2402E-13 | 7.1675E-15 | -3.7251E-17 |
| 16 | -1 | -3.5518E-02 | 8.1971E-03 | -2.0292E-03 | 4.699E-04 | -9.1188E-05 | 1.3604E-05 | -1.4991E-06 | 1.202E-07 | -6.947E-09 | 2.8527E-10 | -8.0991E-12 | 1.5089E-13 | -1.6581E-15 | 8.1389E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.62 | mm | 0.152 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.544 for 1.54 / 55.9,
  1.546 for 1.55 / 56.1, 1.646 for 1.65 / 23.5, 1.671 for 1.67 / 19.2, 1.667 for 1.67 / 20.4 the
  focal length is 6.613 mm and the rays meet; with the printed ones it is 6.48 mm. These finer
  indices are those of common plastics and glasses with the same Abbe number, our choice.
