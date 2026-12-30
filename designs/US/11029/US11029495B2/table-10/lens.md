# Miniature camera lens, 5 elements, 5.56 mm

- lens: US11029495B2/table-10
- source: US11029495B2
- example: Table 10, TABLE-US-00010 in text.md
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
- Field: image heights up to 2.45.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.3574 | 0.913 | 1.55 / 56.1 | element 1, asphere |
| 2 | -9.3705 | 0.06 | air | asphere |
| 3 | 4.6120 | 0.24 | 1.67 / 20.4 | element 2, asphere |
| 4 | 1.5623 | 0.2516 | air | asphere |
| 5 | infinity | 0.058 | air | stop |
| 6 | -18.3231 | 0.24 | 1.55 / 56.1 | element 3, asphere |
| 7 | 5.1820 | 1.2853 | air | asphere |
| 8 | -6.4826 | 0.568 | 1.65 / 23.5 | element 4, asphere |
| 9 | -4.5554 | 0.1241 | air | asphere |
| 10 | -3.8718 | 0.33 | 1.54 / 55.8 | element 5, asphere |
| 11 | -27.6606 | 0.2771 | air | asphere |
| 12 | infinity | 0.21 | 1.52 / 64.2 | filter or cover glass |
| 13 | infinity | 0.3929 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.1415 | -4.6199E-03 | -5.3784E-02 | 1.751E-01 | -3.7891E-01 | 4.2891E-01 | -2.1863E-01 | -3.1405E-02 | 8.1724E-02 | -2.602E-02 |
| 2 | -16.3201 | -1.8771E-02 | 4.4585E-01 | -1.3816E+00 | 2.1547E+00 | -1.3159E+00 | -1.1037E+00 | 2.5603E+00 | -1.7385E+00 | 4.2669E-01 |
| 3 | 15.869 | -1.6372E-01 | 5.9507E-01 | -3.49E-01 | -5.0936E+00 | 2.1997E+01 | -4.4976E+01 | 5.1576E+01 | -3.1801E+01 | 8.2202E+00 |
| 4 | 0.4882 | -1.3278E-01 | 1.0201E+00 | -6.0882E+00 | 4.2665E+01 | -2.004E+02 | 5.9134E+02 | -1.0475E+03 | 1.0197E+03 | -4.173E+02 |
| 6 | -6.0622 | 2.8628E-01 | -9.2109E-01 | 1.0812E+01 | -7.4428E+01 | 3.1725E+02 | -8.5284E+02 | 1.4064E+03 | -1.2981E+03 | 5.1371E+02 |
| 7 | -4.333 | 2.784E-01 | 7.0752E-01 | -8.6897E+00 | 5.9441E+01 | -2.5313E+02 | 6.6952E+02 | -1.0707E+03 | 9.4707E+02 | -3.5537E+02 |
| 8 | 13.9308 | -5.2166E-02 | 3.1512E-01 | -8.3171E-01 | 1.1516E+00 | -9.4364E-01 | 4.6968E-01 | -1.3795E-01 | 2.1839E-02 | -1.4283E-03 |
| 9 | -14.6331 | -1.8311E-01 | 2.8139E-01 | -2.8474E-01 | 1.5601E-01 | -4.9529E-02 | 6.9734E-03 | 1.7513E-03 | -9.2148E-04 | 1.0855E-04 |
| 10 | -7.8551 | -1.8365E-01 | -5.3032E-01 | 1.7227E+00 | -2.1208E+00 | 1.4329E+00 | -5.7531E-01 | 1.3737E-01 | -1.8088E-02 | 1.0142E-03 |
| 11 | -99 | -6.5143E-02 | -4.0786E-01 | 8.3379E-01 | -7.6952E-01 | 4.1449E-01 | -1.3847E-01 | 2.8328E-02 | -3.2561E-03 | 1.612E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.56 | mm | 0.101 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.535 for 1.54 / 55.8,
  1.546 for 1.55 / 56.1, 1.646 for 1.65 / 23.5, 1.667 for 1.67 / 20.4 the focal length is 5.564 mm
  and the rays meet; with the printed ones it is 5.469 mm. These finer indices are those of common
  plastics and glasses with the same Abbe number, our choice.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, none,
  5, 6, 7, 8, 9, 10, 11, 12.
