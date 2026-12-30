# Camera lens, 4 elements, 12.39 mm

- lens: US11112579B2/table-16
- source: US11112579B2
- example: Table 16, in text.md
- type: camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 12.39
- f_number: not given
- half_field_deg: 14.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Optical lens assembly". It has 4
elements and 8 aspheric surfaces. The focal length is 12.39 mm, with a half field of 14.2 degrees.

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
- Half field: 14.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.5348 | air | 0 in the patent, stop |
| 2 | 4.1319 | 2.1228 | 1.546 / 56.11 | 1 in the patent, element 1, asphere |
| 3 | -9.6395 | 0.076 | air | 2 in the patent, asphere |
| 4 | -6.9756 | 2.437 | 1.656 / 21.52 | 3 in the patent, element 2, asphere |
| 5 | -23.8834 | 0.0743 | air | 4 in the patent, asphere |
| 6 | 27.0922 | 1.01 | 1.546 / 56.11 | 5 in the patent, element 3, asphere |
| 7 | 9.1956 | 1.3154 | air | 6 in the patent, asphere |
| 8 | 20.5453 | 1.135 | 1.546 / 56.11 | 7 in the patent, element 4, asphere |
| 9 | 6.0029 | 0.573 | air | 8 in the patent, asphere |
| 10 | infinity | 0.21 | 1.517 / 64.17 | 9 in the patent |
| 11 | infinity | 3.5766 | air | 10 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.4528 | -8.7927E-04 | -1.7372E-04 | -7.8794E-06 | -4.8667E-06 | 0 | 0 |
| 3 | -55.7342 | 1.9857E-04 | -2.0234E-03 | 4.3986E-04 | -3.5462E-05 | 0 | 0 |
| 4 | -26.3067 | 4.5195E-03 | -1.8244E-03 | 4.6683E-04 | -3.5331E-05 | 0 | 0 |
| 5 | -99 | 3.9446E-04 | 4.686E-03 | -8.0377E-04 | 3.7516E-05 | 0 | 0 |
| 6 | -52.0706 | -2.5836E-02 | 1.1621E-02 | -2.198E-03 | 1.1528E-04 | 0 | 0 |
| 7 | 1.6587 | -3.6963E-02 | 9.2692E-03 | -2.0189E-03 | 1.5033E-04 | 0 | 0 |
| 8 | -65.9621 | -5.03E-02 | 5.2044E-03 | -3.6358E-03 | 2.0647E-03 | -6.8624E-04 | 8.531E-05 |
| 9 | 6.4171 | -3.9352E-02 | 4.1385E-03 | -4.0156E-04 | -8.3119E-05 | 2.5457E-05 | -3.2518E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12.39 | mm | 0.0496 | printed | lens table of Table 16 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
