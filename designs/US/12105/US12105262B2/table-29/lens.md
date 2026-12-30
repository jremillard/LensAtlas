# Camera lens, 5 elements, 16.1682 mm

- lens: US12105262B2/table-29
- source: US12105262B2
- example: Table 29, TABLE-US-00029 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16.1682
- half_field_deg: 16.1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by NINGBO SUNNY AUTOMOTIVE OPTECH CO., LTD from the patent "Optical lens assembly and
electronic device". It has 5 elements and 4 aspheric surfaces. The focal length is 16.1682 mm, with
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
| 1 | 9.7194 | 2.1629 | 1.60 / 60.63 | element 1, asphere |
| 2 | 6.9792 | 2.8985 | air | asphere |
| 3 | infinity | 4.0139 | air | stop |
| 4 | 10.6907 | 2.8794 | 1.62 / 63.41 | element 2 |
| 5 | 57.9895 | 1.3246 | air |  |
| 6 | 10.4606 | 4 | 1.62 / 63.88 | element 3 |
| 7 | -14.5603 | 3.8277 | 1.73 / 28.31 | element 4 |
| 8 | 93.2907 | 2.1854 | air |  |
| 9 | -27.3150 | 4.7564 | 1.69 / 31.08 | element 5, asphere |
| 10 | 15.6972 | 0.5665 | air | asphere |
| 11 | infinity | 1.05 | 1.52 / 64.21 | filter or cover glass |
| 12 | infinity | 1.5452 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0.789 | -6.707E-04 | -4.672E-06 | 4.026E-09 | 2.363E-09 | -9.123E-11 |
| 2 | 0.157 | -9.372E-04 | -8.702E-06 | 3.886E-08 | 4.781E-09 | -3.73E-10 |
| 9 | -34.5 | -1.922E-03 | -1.81E-05 | 1.429E-06 | -1.064E-07 | 3.891E-09 |
| 10 | -94.6 | -2.684E-04 | -6.252E-05 | 4.908E-06 | -1.734E-07 | 2.805E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.1682 | mm | 0.0647 | printed | TABLE-US-00029 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.21 the focal length is
  16.18 mm and the rays meet; with the printed ones it is 16.18 mm. These finer indices are those of
  common plastics and glasses with the same Abbe number, our choice.
