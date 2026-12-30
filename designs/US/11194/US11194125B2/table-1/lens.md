# Miniature camera lens, 3 elements, 3.98 mm

- lens: US11194125B2/table-1
- source: US11194125B2
- example: Table 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 3.98
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD. from the patent "Iris lens assembly". It
has 3 elements and 6 aspheric surfaces. The focal length is 3.98 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 500 from surface 1.
- Stop: 0.4501 behind surface 1, as printed in the patent.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: image heights up to 1.4.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.9810 | 0.6128 | 1.53 / 55.8 | element 1, asphere |
| 2 | 3.1953 | 0.7231 | air | asphere |
| 3 | -2.3592 | 0.24 | 1.62 / 23.5 | element 2, asphere |
| 4 | 41.5979 | 0.6052 | air | asphere |
| 5 | -9.8320 | 0.2932 | 1.53 / 55.8 | element 3, asphere |
| 6 | 17.6092 | 0.4153 | air | asphere |
| 7 | infinity | 0.21 | 1.52 / 64.2 | filter or cover glass |
| 8 | infinity | 0.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.1718 | 1.0254E-02 | 3.0138E-02 | -3.1064E-02 | -1.6727E-01 | 2.2603E+00 | -8.474E+00 | 1.6178E+01 | -1.5686E+01 | 6.2594E+00 |
| 2 | 10.6865 | 1.7691E-02 | -1.0452E-01 | 1.2123E+00 | -8.7076E+00 | 3.8492E+01 | -1.0662E+02 | 1.8009E+02 | -1.6931E+02 | 6.8147E+01 |
| 3 | -99 | -8.0842E-01 | 7.7994E+00 | -8.7707E+01 | 7.848E+02 | -5.2582E+03 | 2.3632E+04 | -6.5712E+04 | 9.9793E+04 | -6.1409E+04 |
| 4 | 50 | 4.8225E-01 | 6.703E-01 | -1.8222E+01 | 2.1924E+02 | -1.7178E+03 | 8.5381E+03 | -2.5903E+04 | 4.3625E+04 | -3.1188E+04 |
| 5 | -99 | 5.5793E-02 | -2.4684E-01 | 1.7817E+00 | -7.1271E+00 | 1.7385E+01 | -2.4781E+01 | 1.9027E+01 | -6.2447E+00 | 1.8396E-01 |
| 6 | 50 | -7.1242E-02 | 1.103E-01 | -1.3744E+00 | 6.7488E+00 | -1.9091E+01 | 3.2878E+01 | -3.3786E+01 | 1.8989E+01 | -4.4811E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.98 | mm | 0.0472 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals, so the focal length that follows from the table
  (3.94 mm) can differ a little from the printed one.
- The patent prints +4.4811E+00 for A20 of surface 6. The signs of the other terms alternate, and
  with the minus sign the ray at 18 degrees reaches the image at 1.35, close to the printed image
  height of 1.4. The minus sign is used here.
