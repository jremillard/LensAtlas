# Miniature camera lens, 5 elements, 5.56 mm

- lens: US11029495B2/table-22
- source: US11029495B2
- example: Table 22, TABLE-US-00022 in text.md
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
| 1 | 1.3581 | 0.9127 | 1.55 / 56.1 | element 1, asphere |
| 2 | -9.4374 | 0.06 | air | asphere |
| 3 | 4.5965 | 0.24 | 1.67 / 20.4 | element 2, asphere |
| 4 | 1.5600 | 0.2556 | air | asphere |
| 5 | infinity | 0.0601 | air | stop |
| 6 | -16.8909 | 0.24 | 1.55 / 56.1 | element 3, asphere |
| 7 | 5.3774 | 1.2833 | air | asphere |
| 8 | -6.5036 | 0.5687 | 1.65 / 23.5 | element 4, asphere |
| 9 | -4.5319 | 0.1247 | air | asphere |
| 10 | -3.7922 | 0.33 | 1.54 / 55.8 | element 5, asphere |
| 11 | -26.3490 | 0.2719 | air | asphere |
| 12 | infinity | 0.21 | 1.52 / 64.2 | filter or cover glass |
| 13 | infinity | 0.3931 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.1427 | -5.0831E-03 | -4.9156E-02 | 1.4776E-01 | -2.8654E-01 | 2.4335E-01 | 6.1936E-03 | -1.9246E-01 | 1.4443E-01 | -3.6215E-02 |
| 2 | -15.3543 | -2.1051E-02 | 4.7062E-01 | -1.514E+00 | 2.6058E+00 | -2.3305E+00 | 3.7934E-01 | 1.2175E+00 | -1.0586E+00 | 2.8001E-01 |
| 3 | 15.9674 | -1.6582E-01 | 6.3167E-01 | -6.3059E-01 | -3.7578E+00 | 1.7983E+01 | -3.7348E+01 | 4.2734E+01 | -2.6117E+01 | 6.6695E+00 |
| 4 | 0.5003 | -1.3459E-01 | 1.0824E+00 | -6.9271E+00 | 4.8944E+01 | -2.2863E+02 | 6.7033E+02 | -1.1816E+03 | 1.1462E+03 | -4.6813E+02 |
| 6 | -49.3423 | 2.8337E-01 | -8.5062E-01 | 9.577E+00 | -6.3238E+01 | 2.5929E+02 | -6.7137E+02 | 1.0678E+03 | -9.5152E+02 | 3.64E+02 |
| 7 | -3.8148 | 2.7743E-01 | 6.9732E-01 | -8.5855E+00 | 5.8664E+01 | -2.4863E+02 | 6.5396E+02 | -1.04E+03 | 9.1521E+02 | -3.4178E+02 |
| 8 | 13.8094 | -5.5156E-02 | 3.3313E-01 | -8.8669E-01 | 1.2452E+00 | -1.0378E+00 | 5.2584E-01 | -1.5742E-01 | 2.5472E-02 | -1.712E-03 |
| 9 | -15.2678 | -1.8112E-01 | 2.6031E-01 | -2.3144E-01 | 8.9406E-02 | -2.3829E-04 | -1.6359E-02 | 8.7611E-03 | -2.131E-03 | 1.988E-04 |
| 10 | -7.7297 | -1.6394E-01 | -6.3485E-01 | 1.9621E+00 | -2.4127E+00 | 1.6417E+00 | -6.6581E-01 | 1.6083E-01 | -2.1441E-02 | 1.2178E-03 |
| 11 | -87.8402 | -5.3694E-02 | -4.5152E-01 | 9.1128E-01 | -8.4585E-01 | 4.5951E-01 | -1.5479E-01 | 3.1903E-02 | -3.6915E-03 | 1.8385E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.56 | mm | 0.1 | printed | TABLE-US-00022 or the text next to it |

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
