# Miniature camera lens, 5 elements, 5.48 mm

- lens: US11372208B2/table-4
- source: US11372208B2
- example: Table 4, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.48
- half_field_deg: 30.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Imaging lens assembly".
It has 5 elements and 10 aspheric surfaces. The focal length is 5.48 mm, with a half field of 30.7
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.4587 behind surface 1, as printed in the patent.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 30.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.3930 | 0.6708 | 1.55 / 56.1 | element 1, asphere |
| 2 | 9.7726 | 0.2194 | air | asphere |
| 3 | -5.2246 | 0.23 | 1.64 / 23.5 | element 2, asphere |
| 4 | 8.4882 | 0.4425 | air | asphere |
| 5 | -16.9108 | 0.2442 | 1.67 / 20.4 | element 3, asphere |
| 6 | -12.0792 | 1.0002 | air | asphere |
| 7 | 3.2997 | 0.3812 | 1.55 / 56.1 | element 4, asphere |
| 8 | 1.8090 | 0.2706 | air | asphere |
| 9 | 7.7906 | 0.6292 | 1.64 / 23.5 | element 5, asphere |
| 10 | 9.8750 | 0.332 | air | asphere |
| 11 | infinity | 0.3 | 1.52 / 64.2 | filter or cover glass |
| 12 | infinity | 0.59 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -8.9918 | 4.205E-01 | -7.3219E-01 | 1.6805E+00 | -3.2484E+00 | 4.7493E+00 | -4.7776E+00 | 3.0649E+00 | -1.1108E+00 | 1.7075E-01 |
| 2 | -37.3832 | -1.6798E-02 | 1.0165E-01 | -5.5495E-01 | 2.2228E+00 | -5.5595E+00 | 8.7348E+00 | -8.4115E+00 | 4.5437E+00 | -1.0592E+00 |
| 3 | -4.4405 | 1.6283E-02 | 5.3669E-02 | 4.7048E-01 | -2.487E+00 | 6.4952E+00 | -1.0364E+01 | 1.0001E+01 | -5.3293E+00 | 1.1883E+00 |
| 4 | -17.1255 | 4.7864E-02 | 2.4123E-01 | -4.1962E-01 | 8.744E-01 | -2.865E-01 | -3.4161E+00 | 8.6059E+00 | -8.6053E+00 | 3.3036E+00 |
| 5 | 99 | -1.5759E-01 | 1.1379E-01 | -6.3794E-02 | 7.0193E-01 | -2.4291E+00 | 4.6734E+00 | -5.2284E+00 | 3.1336E+00 | -7.7553E-01 |
| 6 | 52.758 | -1.4668E-01 | 3.0739E-01 | -9.7818E-01 | 3.0271E+00 | -5.8956E+00 | 7.3616E+00 | -5.7081E+00 | 2.4895E+00 | -4.663E-01 |
| 7 | -12.9952 | -1.4538E-01 | 1.0646E-04 | 3.2207E-02 | -3.9778E-02 | 3.7602E-02 | -2.0688E-02 | 6.2202E-03 | -9.402E-04 | 5.42048E-05 |
| 8 | -4.8637 | -9.3019E-02 | 1.6767E-02 | 2.0125E-03 | -9.2111E-04 | -1.9679E-03 | 1.6298E-03 | -5.3021E-04 | 8.1029E-05 | -4.8272E-06 |
| 9 | 3.2472 | -6.1503E-02 | 3.1835E-02 | -7.263E-03 | -2.2901E-03 | 1.8182E-03 | -4.59E-04 | 5.4936E-05 | -2.7631E-06 | 1.9396E-08 |
| 10 | -28.0129 | -6.8956E-02 | 2.6831E-02 | -9.8077E-03 | 4.9309E-03 | -2.1351E-03 | 5.6256E-04 | -8.4676E-05 | 6.805E-06 | -2.2856E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.48 | mm | 0.145 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.546 for 1.55 / 56.1,
  1.644 for 1.64 / 23.5, 1.667 for 1.67 / 20.4 the focal length is 5.482 mm and the rays meet; with
  the printed ones it is 5.346 mm. These finer indices are those of common plastics and glasses with
  the same Abbe number, our choice.
