# Miniature camera lens, 4 elements, 1.26 mm

- lens: US11199699B2/embodiment-1
- source: US11199699B2
- example: Embodiment 1, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.26
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD. from the patent "Camera lens assembly".
It has 4 elements and 8 aspheric surfaces. The focal length is 1.26 mm.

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
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.1465 | 1 | 1.53 / 55.8 | element 1, asphere |
| 2 | 1.3397 | 2.1678 | air | asphere |
| 3 | 30.6353 | 0.3 | 1.62 / 23.5 | element 2, asphere |
| 4 | 13.5325 | 0.5548 | air | asphere |
| 5 | infinity | 0.3573 | air | stop in the patent, stop |
| 6 | 30.5977 | 1.0396 | 1.53 / 55.8 | 5 in the patent, element 3, asphere |
| 7 | -2.4003 | 0.666 | air | 6 in the patent, asphere |
| 8 | 7.4365 | 1.3874 | 1.62 / 23.5 | 7 in the patent, element 4, asphere |
| 9 | -2.7699 | 1.7089 | air | 8 in the patent, asphere |
| 10 | infinity | 0.21 | 1.52 / 64.2 | 9 in the patent |
| 11 | infinity | 0.6082 | air | 10 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1.6067 | 9.0896E-03 | -1.8572E-03 | 2.2576E-04 | -1.6382E-05 | 6.9608E-07 | -1.5659E-08 | 1.3773E-10 |
| 2 | -1.8581 | 6.6559E-02 | 1.105E-02 | -1.1686E-02 | 1.5893E-03 | 1.3646E-03 | -5.314E-04 | 5.1939E-05 |
| 3 | 0 | -1.5764E-02 | 7.6595E-02 | -1.0538E-01 | 9.1548E-02 | -4.5284E-02 | 1.106E-02 | -1.0276E-03 |
| 4 | 0 | 3.6271E-02 | 3.5495E-02 | 2.4384E-02 | -9.8866E-02 | 1.3796E-01 | -8.195E-02 | 1.8408E-02 |
| 6 | -199.6758 | -3.4757E-03 | -2.3235E-03 | 9.988E-03 | -1.1401E-02 | 5.8129E-03 | -1.3271E-03 | 1.0943E-04 |
| 7 | -0.0962 | -1.9772E-03 | -4.8667E-03 | 9.1691E-05 | 1.1064E-03 | -7.0374E-04 | 3.6071E-05 | 2.807E-05 |
| 8 | -23.6703 | 8.4778E-03 | 6.7589E-04 | -4.8631E-04 | 5.0058E-04 | -2.136E-04 | 3.9971E-05 | -3.0084E-06 |
| 9 | 0 | 2.608E-02 | -1.0049E-03 | 1.0938E-03 | -1.9456E-04 | 5.4199E-05 | -1.5228E-05 | 1.2409E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.26 | mm | 0.006 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
