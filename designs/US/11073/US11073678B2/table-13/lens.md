# Miniature camera lens, 4 elements, 2.1 mm

- lens: US11073678B2/table-13
- source: US11073678B2
- example: Table 13, TABLE-US-00013 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.1
- half_field_deg: 49.63
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Optical imaging system".
It has 4 elements and 8 aspheric surfaces. The focal length is 2.1 mm, with a half field of 49.63
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 49.63 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -5.0368 | 0.5075 | 1.64 / 23.5 | element 1, asphere |
| 2 | -3.4988 | 0.7039 | air | asphere |
| 3 | infinity | 0.3057 | air | stop |
| 4 | 18.8386 | 0.6511 | 1.55 / 56.1 | element 2, asphere |
| 5 | 29.4088 | 0.1894 | air | asphere |
| 6 | 13.9462 | 0.827 | 1.55 / 56.1 | element 3, asphere |
| 7 | -0.8184 | 0.05 | air | asphere |
| 8 | 1.1716 | 0.3903 | 1.67 / 20.4 | element 4, asphere |
| 9 | 0.5450 | 0.5113 | air | asphere |
| 10 | infinity | 0.21 | 1.52 / 64.2 | filter or cover glass |
| 11 | infinity | 0.554 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -6.1429 | 6.6925E-02 | -2.7489E-02 | 7.1919E-03 | -1.0273E-03 | 5.9839E-05 | 0 |
| 2 | -26.8144 | 5.1807E-02 | -3.669E-02 | 1.6372E-02 | -4.2085E-03 | 5.5814E-04 | -2.9059E-05 |
| 4 | 20.3667 | -1.9607E-01 | 1.847E-01 | -1.0192E-01 | -1.2674E+00 | 2.7884E+00 | -1.7473E+00 |
| 5 | 7.9284 | -1.5153E-01 | 6.3803E-02 | -4.9457E-01 | 7.4055E-01 | -5.9016E-01 | 1.8607E-01 |
| 6 | 0 | 1.8882E-01 | -2.5719E-01 | 2.1884E-01 | -1.2943E-01 | 4.0084E-02 | -4.7204E-03 |
| 7 | -4.1466 | -4.89E-02 | 6.7884E-02 | 3.8017E-02 | -5.1088E-02 | 1.676E-02 | -1.797E-03 |
| 8 | -1.4426 | -3.6605E-01 | 1.9925E-01 | -1.292E-01 | 5.797E-02 | -1.2466E-02 | 1.0053E-03 |
| 9 | -3.2277 | -1.5304E-01 | 6.0152E-02 | -1.8197E-02 | 3.2496E-03 | -3.1456E-04 | 1.6805E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.1 | mm | 0.0255 | printed | TABLE-US-00013 or the text next to it |
| ih | image height of the chief ray, magnitude | 49.63 deg | 2.4 | mm | 0.048 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.546 for 1.55 / 56.1,
  1.639 for 1.64 / 23.5, 1.667 for 1.67 / 20.4 the focal length is 2.103 mm and the rays meet; with
  the printed ones it is 2.08 mm. These finer indices are those of common plastics and glasses with
  the same Abbe number, our choice.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, none, 3, 4,
  5, 6, 7, 8, 9, 10.
