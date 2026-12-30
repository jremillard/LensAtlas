# Camera lens, 5 elements, 16.6941 mm

- lens: US12105262B2/table-27
- source: US12105262B2
- example: Table 27, TABLE-US-00027 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16.6941
- half_field_deg: 16.1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by NINGBO SUNNY AUTOMOTIVE OPTECH CO., LTD from the patent "Optical lens assembly and
electronic device". It has 5 elements and 4 aspheric surfaces. The focal length is 16.6941 mm, with
a half field of 16.1 degrees.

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
- Half field: 16.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.3994 | 1.9162 | 1.59 / 61.12 | element 1, asphere |
| 2 | 5.7740 | 1.3327 | air | asphere |
| 3 | infinity | 3.0594 | air | stop |
| 4 | -45.7071 | 4.7544 | 1.62 / 63.88 | element 2 |
| 5 | -11.1557 | 0.1 | air |  |
| 6 | 8.8460 | 3.9974 | 1.62 / 63.41 | element 3 |
| 7 | -34.7818 | 4.3431 | 1.73 / 28.31 | element 4 |
| 8 | 9.7807 | 2.8527 | air |  |
| 9 | -53.6871 | 3.5863 | 1.65 / 33.84 | element 5, asphere |
| 10 | -131.2685 | 0.9689 | air | asphere |
| 11 | infinity | 1.05 | 1.52 / 64.21 | filter or cover glass |
| 12 | infinity | 1.9052 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0.021 | -7.937E-04 | -1.022E-05 | -5.59E-07 | 2.308E-08 | -3.466E-10 |
| 2 | -0.173 | -1.073E-03 | -1.928E-05 | -1.09E-06 | 6.519E-08 | -1.342E-09 |
| 9 | 92 | -9.882E-04 | -6.257E-06 | 3.487E-09 | -1.567E-08 | 1.397E-09 |
| 10 | 63 | -1.186E-03 | 3.027E-05 | -2.05E-06 | 1.102E-07 | -1.704E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.6941 | mm | 0.0668 | printed | TABLE-US-00027 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.21 the focal length is
  16.7 mm and the rays meet; with the printed ones it is 16.7 mm. These finer indices are those of
  common plastics and glasses with the same Abbe number, our choice.
