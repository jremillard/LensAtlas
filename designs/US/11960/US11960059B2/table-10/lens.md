# Miniature camera lens, 5 elements, 3.82 mm

- lens: US11960059B2/table-10
- source: US11960059B2
- example: Table 10, TABLE-US-00010 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.82
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd from the patent "Optical imaging system".
It has 5 elements and 10 aspheric surfaces. The focal length is 3.82 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.3647 behind surface 1, as printed in the patent.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: image heights up to 3.34.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.3334 | 0.6176 | 1.55 / 56.1 | element 1, asphere |
| 2 | 5.3984 | 0.0648 | air | asphere |
| 3 | 7.8006 | 0.232 | 1.67 / 20.4 | element 2, asphere |
| 4 | 3.2403 | 0.4175 | air | asphere |
| 5 | -8.8282 | 0.3216 | 1.55 / 47.9 | element 3, asphere |
| 6 | -14.1710 | 0.4507 | air | asphere |
| 7 | 75.5814 | 0.5175 | 1.55 / 56.1 | element 4, asphere |
| 8 | -1.6117 | 0.4567 | air | asphere |
| 9 | -1.7705 | 0.363 | 1.55 / 42.1 | element 5, asphere |
| 10 | 4.2104 | 0.2055 | air | asphere |
| 11 | infinity | 0.3 | 1.52 / 64.2 | filter or cover glass |
| 12 | infinity | 0.423 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -2.163 | 1.0874E-01 | 6.2222E-02 | -3.1218E-01 | 8.9495E-01 | -1.4347E+00 | 1.2065E+00 | -4.3873E-01 |
| 2 | -12.8304 | -1.6459E-01 | 1.1335E-01 | 4.1794E-01 | -1.4499E+00 | 2.0154E+00 | -1.4536E+00 | 4.1486E-01 |
| 3 | 0 | -2.071E-01 | 3.0988E-01 | 4.2942E-01 | -1.8791E+00 | 2.6865E+00 | -1.7534E+00 | 4.2392E-01 |
| 4 | -8.6089 | -1.285E-02 | 2.5623E-01 | 2.4002E-01 | -1.3206E+00 | 2.7926E+00 | -3.0426E+00 | 1.7847E+00 |
| 5 | -23.1775 | -2.3993E-01 | -3.2976E-01 | 2.2161E+00 | -8.3135E+00 | 1.6819E+01 | -1.7954E+01 | 8.0656E+00 |
| 6 | -15.71 | -2.3353E-01 | 2.9224E-02 | -8.5734E-02 | 8.9295E-02 | -2.0911E-02 | -5.5478E-02 | 6.7305E-02 |
| 7 | -26.3 | -5.7017E-02 | 3.6496E-02 | -1.0962E-01 | 8.2574E-02 | -5.0085E-02 | 2.2042E-02 | -3.7216E-03 |
| 8 | -0.7381 | 9.0372E-02 | -1.0201E-02 | 4.6944E-03 | -3.5802E-02 | 2.8824E-02 | -8.5775E-03 | 8.9736E-04 |
| 9 | -6.2951 | -9.7099E-02 | 6.7284E-02 | -2.1344E-02 | 4.4035E-03 | -6.0643E-04 | 5.0043E-05 | -1.8489E-06 |
| 10 | -26.3 | -5.8821E-02 | 2.1739E-02 | -6.2347E-03 | 9.3836E-04 | -7.7001E-05 | 5.3669E-06 | -2.8902E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.82 | mm | 0.0972 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.545 for 1.55 / 56.1,
  1.669 for 1.67 / 20.4 the focal length is 3.815 mm and the rays meet; with the printed ones it is
  3.732 mm. These finer indices are those of common plastics and glasses with the same Abbe number,
  our choice.
