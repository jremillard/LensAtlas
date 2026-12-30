# Miniature camera lens, 5 elements, 5.56 mm

- lens: US11029495B2/table-19
- source: US11029495B2
- example: Table 19, TABLE-US-00019 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.56
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD. from the patent "Optical imaging lens
assembly". It has 5 elements and 10 aspheric surfaces. The focal length is 5.56 mm.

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
- Field: image heights up to 2.24.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.3572 | 0.8972 | 1.55 / 56.1 | element 1, asphere |
| 2 | -9.5086 | 0.06 | air | asphere |
| 3 | 4.6002 | 0.24 | 1.67 / 20.4 | element 2, asphere |
| 4 | 1.5716 | 0.2658 | air | asphere |
| 5 | infinity | 0.048 | air | stop |
| 6 | -18.5678 | 0.24 | 1.55 / 56.1 | element 3, asphere |
| 7 | 5.1680 | 1.3046 | air | asphere |
| 8 | -6.5840 | 0.573 | 1.65 / 23.5 | element 4, asphere |
| 9 | -4.6292 | 0.1264 | air | asphere |
| 10 | -3.7707 | 0.33 | 1.54 / 55.8 | element 5, asphere |
| 11 | -24.3125 | 0.2619 | air | asphere |
| 12 | infinity | 0.21 | 1.52 / 64.2 | filter or cover glass |
| 13 | infinity | 0.3931 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.1446 | -4.5938E-03 | -5.3558E-02 | 1.7652E-01 | -3.881E-01 | 4.5122E-01 | -2.4753E-01 | -1.1271E-02 | 7.4881E-02 | -2.5209E-02 |
| 2 | -17.4473 | -2.3869E-02 | 4.9728E-01 | -1.7095E+00 | 3.4016E+00 | -4.2077E+00 | 3.0566E+00 | -1.0615E+00 | 8.2907E-03 | 6.8464E-02 |
| 3 | 16.0155 | -1.6972E-01 | 6.7731E-01 | -1.0039E+00 | -2.0835E+00 | 1.3623E+01 | -3.0477E+01 | 3.6298E+01 | -2.2844E+01 | 5.9801E+00 |
| 4 | 0.4795 | -1.3305E-01 | 1.0361E+00 | -6.0354E+00 | 4.0277E+01 | -1.812E+02 | 5.1682E+02 | -8.8967E+02 | 8.4444E+02 | -3.3759E+02 |
| 6 | -79.2621 | 2.7461E-01 | -5.9291E-01 | 6.2529E+00 | -3.7856E+01 | 1.3886E+02 | -3.1478E+02 | 4.2892E+02 | -3.1946E+02 | 9.9307E+01 |
| 7 | -3.1779 | 2.7994E-01 | 6.1832E-01 | -7.031E+00 | 4.4483E+01 | -1.7712E+02 | 4.42E+02 | -6.7198E+02 | 5.6866E+02 | -2.0515E+02 |
| 8 | 13.9771 | -5.618E-02 | 3.3246E-01 | -8.7679E-01 | 1.2183E+00 | -1.0021E+00 | 4.9823E-01 | -1.4501E-01 | 2.2493E-02 | -1.418E-03 |
| 9 | -13.7149 | -1.8317E-01 | 2.7156E-01 | -2.6247E-01 | 1.4684E-01 | -6.0258E-02 | 1.8995E-02 | -3.0299E-03 | -4.8063E-05 | 4.734E-05 |
| 10 | -8.3325 | -1.4631E-01 | -7.1967E-01 | 2.1191E+00 | -2.5652E+00 | 1.7273E+00 | -6.9412E-01 | 1.6614E-01 | -2.1936E-02 | 1.2333E-03 |
| 11 | -27.0008 | -3.213E-02 | -5.1984E-01 | 1.0176E+00 | -9.4278E-01 | 5.1504E-01 | -1.7498E-01 | 3.6425E-02 | -4.2599E-03 | 2.1451E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.56 | mm | 0.0998 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.535 for 1.54 / 55.8,
  1.546 for 1.55 / 56.1, 1.646 for 1.65 / 23.5, 1.667 for 1.67 / 20.4 the focal length is 5.565 mm
  and the rays meet; with the printed ones it is 5.47 mm. These finer indices are those of common
  plastics and glasses with the same Abbe number, our choice.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, none,
  5, 6, 7, 8, 9, 10, 11, 12.
