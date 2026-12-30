# Miniature camera lens, 6 elements, 1.02 mm

- lens: US11550131B2/table-1
- source: US11550131B2
- example: Table 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.02
- half_field_deg: 60.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd from the patent "Imaging apparatus and
electronic device". It has 6 elements and 12 aspheric surfaces. The focal length is 1.02 mm, with a
half field of 60.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 30 from surface 1.
- Stop: surface 5.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 60.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 48.9181 | 0.1717 | 1.55 / 56.1 | element 1, asphere |
| 2 | 0.9828 | 0.4709 | air | asphere |
| 3 | 0.9552 | 0.1926 | 1.62 / 25.9 | element 2, asphere |
| 4 | 1.3329 | 0.2959 | air | asphere |
| 5 | infinity | 0.0348 | air | stop |
| 6 | 2.3896 | 0.3752 | 1.55 / 56.1 | element 3, asphere |
| 7 | -1.0077 | 0.2202 | air | asphere |
| 8 | -2.0530 | 0.141 | 1.68 / 19.2 | element 4, asphere |
| 9 | 5.1618 | 0.0419 | air | asphere |
| 10 | 4.1621 | 0.5219 | 1.55 / 56.1 | element 5, asphere |
| 11 | -1.2053 | 0.213 | air | asphere |
| 12 | 0.5118 | 0.2234 | 1.64 / 24.0 | element 6, asphere |
| 13 | 0.4359 | 0.2481 | air | asphere |
| 14 | infinity | 0.066 | 1.52 / 64.2 | filter or cover glass |
| 15 | infinity | 0.3474 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 7.6428E-02 | -5.991E-02 | 3.4612E-02 | -1.39E-02 | 3.816E-03 | -6.8E-04 | 7.04E-05 | -3.2E-06 |
| 2 | -0.3795 | 5.6381E-01 | -1.0786E+00 | -3.7964E-01 | 3.4466E+00 | -4.408E+00 | 1.7465E+00 | 0 | 0 |
| 3 | 0.2138 | -4.918E-02 | 6.9162E-01 | -4.42E+00 | 2.1239E+01 | -3.2053E+01 | 0 | 0 | 0 |
| 4 | 6.6372 | 2.8284E-01 | 3.4887E-01 | 4.6342E+00 | -7.9692E+00 | 5.1564E+01 | 0 | 0 | 0 |
| 6 | 9.3748 | -6.841E-02 | -2.7907E-01 | -4.479E-02 | -7.0481E+00 | 0 | 0 | 0 | 0 |
| 7 | 1.6145 | -2.071E-02 | 3.304E-03 | 4.75E-02 | -2.4034E-01 | 3.0599E-01 | 2.4885E-01 | -8.2666E-01 | 4.7055E-01 |
| 8 | 5.1264 | -7.117E-02 | -2.2354E-01 | 1.2634E+00 | -3.3628E+00 | 5.1862E+00 | -4.8404E+00 | 2.5271E+00 | -5.5642E-01 |
| 9 | 0 | -2.574E-02 | -3.4577E-01 | 1.1467E+00 | -1.9234E+00 | 1.962E+00 | -1.2139E+00 | 4.1831E-01 | -6.152E-02 |
| 10 | -71.1483 | 3.7059E-02 | -3.2172E-01 | 6.7775E-01 | -8.5848E-01 | 7.0967E-01 | -3.6305E-01 | 1.0344E-01 | -1.259E-02 |
| 11 | 0.309 | -1.9026E-01 | 4.7733E-01 | -7.993E-01 | 8.9298E-01 | -6.4741E-01 | 2.9131E-01 | -7.228E-02 | 7.435E-03 |
| 12 | -3.3479 | -1.0664E-01 | -5.5E-04 | 1.1218E-02 | 5.53E-04 | -3.09E-03 | 1.267E-03 | -2.1E-04 | 1.36E-05 |
| 13 | -2.3649 | -1.261E-01 | 5.9629E-02 | -1.955E-02 | 3.975E-03 | -4.4E-04 | 1.84E-05 | 8.93E-07 | -8.4E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.02 | mm | 0.0149 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.546 for 1.55 / 56.1,
  1.615 for 1.62 / 25.9, 1.635 for 1.64 / 24.0, 1.678 for 1.68 / 19.2 the focal length is 1.024 mm
  and the rays meet; with the printed ones it is 1.011 mm. These finer indices are those of common
  plastics and glasses with the same Abbe number, our choice.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, none,
  5, 6, 7, 8, 9, 10, 11, 12, 13, 14.
- The object is at the printed distance 30, a close one. The image height is 1.83.
