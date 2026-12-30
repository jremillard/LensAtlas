# Miniature camera lens, 6 elements, 4.3 mm

- lens: US11493731B2/table-1
- source: US11493731B2
- example: Table 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd from the patent "Optical imaging lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 4.3 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.4502 behind surface 1, as printed in the patent.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: image heights up to 3.62.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.6027 | 0.6748 | 1.55 / 56.1 | element 1, asphere |
| 2 | 9.7607 | 0.04 | air | asphere |
| 3 | 3.1360 | 0.23 | 1.67 / 20.4 | element 2, asphere |
| 4 | 1.9074 | 0.2129 | air | asphere |
| 5 | 20.3073 | 0.3798 | 1.55 / 56.1 | element 3, asphere |
| 6 | -13.6423 | 0.1547 | air | asphere |
| 7 | -7.5170 | 0.3396 | 1.67 / 20.4 | element 4, asphere |
| 8 | -58.6254 | 0.2406 | air | asphere |
| 9 | -3.2793 | 0.4118 | 1.65 / 23.5 | element 5, asphere |
| 10 | -1.6948 | 1.1072 | air | asphere |
| 11 | -2.2787 | 0.3 | 1.54 / 55.7 | element 6, asphere |
| 12 | 9.5395 | 0.2226 | air | asphere |
| 13 | infinity | 0.4121 | 1.52 / 64.2 | filter or cover glass |
| 14 | infinity | 0.2039 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.4623 | -2.0654E-02 | 9.9813E-02 | -4.6267E-01 | 1.3165E+00 | -2.4168E+00 | 2.8586E+00 | -2.098E+00 | 8.6876E-01 | -1.5472E-01 |
| 2 | 53.6006 | -8.1455E-02 | 4.5637E-01 | -1.3535E+00 | 3.2167E+00 | -5.9473E+00 | 8.0665E+00 | -7.3275E+00 | 3.9132E+00 | -9.2602E-01 |
| 3 | 1.328 | -1.6639E-01 | 5.0861E-01 | -1.1825E+00 | 2.28E+00 | -3.8242E+00 | 5.4921E+00 | -5.8224E+00 | 3.7176E+00 | -1.0493E+00 |
| 4 | 2.3977 | -1.4579E-01 | 1.5925E-01 | -1.4604E-01 | -3.0112E-01 | 7.1166E-01 | 2.7449E-01 | -2.4301E+00 | 2.8553E+00 | -1.1258E+00 |
| 5 | 0 | 9.3836E-03 | -1.8393E-01 | 8.0243E-01 | -2.09E+00 | 2.9321E+00 | -2.2114E+00 | 7.2507E-01 | 0 | 0 |
| 6 | 26.9167 | -2.3849E-02 | -2.8819E-02 | 1.0116E-01 | -1.6003E-01 | 3.2623E-02 | -2.0248E-03 | 5.6948E-03 | 0 | 0 |
| 7 | 48.0022 | -1.389E-01 | -2.0358E-03 | 1.0722E-01 | -1.4494E-01 | 1.8239E-01 | -2.3906E-01 | 1.1554E-01 | 0 | 0 |
| 8 | -86.1712 | -1.169E-01 | -4.1245E-02 | -9.7302E-03 | 1.7842E-02 | -1.9741E-03 | -1.4455E-03 | 3.6581E-03 | 0 | 0 |
| 9 | 6.0007 | 8.7183E-02 | -2.4667E-01 | 8.5391E-01 | -2.247E+00 | 3.4946E+00 | -3.4576E+00 | 2.1617E+00 | -7.7373E-01 | 1.1997E-01 |
| 10 | -1.5502 | 8.8217E-02 | -1.6366E-01 | 4.7124E-01 | -7.5286E-01 | 6.8146E-01 | -3.6755E-01 | 1.175E-01 | -2.0587E-02 | 1.5236E-03 |
| 11 | -7.1865 | -9.014E-03 | 1.3641E-03 | 4.3495E-05 | -3.4864E-06 | -5.4808E-07 | -1.9178E-08 | 3.8623E-09 | 0 | 0 |
| 12 | 7.3088 | -2.1625E-02 | 2.0854E-03 | -2.4296E-04 | -8.8597E-06 | 9.6611E-07 | 1.1333E-07 | -6.0665E-09 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.3 | mm | 0.0749 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.535 for 1.54 / 55.7,
  1.546 for 1.55 / 56.1, 1.646 for 1.65 / 23.5, 1.669 for 1.67 / 20.4 the focal length is 4.301 mm
  and the rays meet; with the printed ones it is 4.233 mm. These finer indices are those of common
  plastics and glasses with the same Abbe number, our choice.
