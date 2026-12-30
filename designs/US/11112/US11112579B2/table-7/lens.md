# Camera lens, 4 elements, 12.55 mm

- lens: US11112579B2/table-7
- source: US11112579B2
- example: Table 7, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 12.55
- f_number: not given
- half_field_deg: 14.1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Optical lens assembly". It has 4
elements and 8 aspheric surfaces. The focal length is 12.55 mm, with a half field of 14.1 degrees.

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
- Half field: 14.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.6768 | air | 0 in the patent, stop |
| 2 | 4.0185 | 2.1166 | 1.546 / 56.11 | 1 in the patent, element 1, asphere |
| 3 | -27.4263 | 0.0631 | air | 2 in the patent, asphere |
| 4 | -11.2348 | 2.3963 | 1.656 / 21.52 | 3 in the patent, element 2, asphere |
| 5 | 37.165 | 0.1 | air | 4 in the patent, asphere |
| 6 | 9.1293 | 1.01 | 1.546 / 56.11 | 5 in the patent, element 3, asphere |
| 7 | 9.4671 | 1.265 | air | 6 in the patent, asphere |
| 8 | 16.6904 | 1.0908 | 1.546 / 56.11 | 7 in the patent, element 4, asphere |
| 9 | 5.5696 | 0.6373 | air | 8 in the patent, asphere |
| 10 | infinity | 0.21 | 1.517 / 64.17 | 9 in the patent |
| 11 | infinity | 3.6409 | air | 10 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.4606 | -9.5776E-04 | -1.3906E-04 | -1.7316E-05 | -3.9531E-06 | 0 | 0 |
| 3 | -60.7129 | -3.2613E-04 | -1.591E-03 | 2.6821E-04 | -1.6899E-05 | 0 | 0 |
| 4 | -27.2086 | 4.5629E-03 | -1.3099E-03 | 2.7187E-04 | -1.5392E-05 | 0 | 0 |
| 5 | -87.2996 | -5.6317E-03 | 8.5925E-03 | -1.7499E-03 | 1.1178E-04 | 0 | 0 |
| 6 | -8.2628 | -3.1859E-02 | 1.5468E-02 | -3.15E-03 | 2.1747E-04 | 0 | 0 |
| 7 | 6.5794 | -3.6185E-02 | 9.1878E-03 | -1.8097E-03 | 1.4458E-04 | 0 | 0 |
| 8 | 27.8019 | -5.1734E-02 | 3.129E-03 | -6.3174E-04 | 5.5784E-04 | -2.5819E-04 | 3.7214E-05 |
| 9 | 6.0206 | -4.0498E-02 | 2.4209E-03 | 1.1661E-03 | -7.6995E-04 | 1.7626E-04 | -1.7802E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12.55 | mm | 0.0502 | printed | Table 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints two rows for S1 (-9.6000E-04, ... and -9.5776E-04, ...). The second one is used:
  the first is the row of table 5, and the rays meet better with the second.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
