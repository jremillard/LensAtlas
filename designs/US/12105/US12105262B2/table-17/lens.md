# Camera lens, 5 elements, 16.8176 mm

- lens: US12105262B2/table-17
- source: US12105262B2
- example: Table 17, TABLE-US-00017 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16.8176
- half_field_deg: 16.1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by NINGBO SUNNY AUTOMOTIVE OPTECH CO., LTD from the patent "Optical lens assembly and
electronic device". It has 5 elements and 4 aspheric surfaces. The focal length is 16.8176 mm, with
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
| 1 | 7.3163 | 1.9906 | 1.59 / 61.12 | element 1, asphere |
| 2 | 5.6801 | 1.6726 | air | asphere |
| 3 | infinity | 3.1925 | air | stop |
| 4 | -36.9238 | 3.976 | 1.62 / 63.88 | element 2 |
| 5 | -10.8569 | 0.1 | air |  |
| 6 | 8.6798 | 3.9462 | 1.62 / 63.41 | element 3 |
| 7 | -31.8962 | 4.1326 | 1.73 / 28.31 | element 4 |
| 8 | 10.0854 | 2.5036 | air |  |
| 9 | -49.5710 | 3.4796 | 1.65 / 33.84 | element 5, asphere |
| 10 | -71.2155 | 1.246 | air | asphere |
| 11 | infinity | 1.05 | 1.52 / 64.21 | filter or cover glass |
| 12 | infinity | 2.0724 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0.029 | -7.24E-04 | -1.089E-05 | -5.696E-07 | 2.501E-08 | -1.278E-10 |
| 2 | -0.178 | -1.063E-03 | -1.898E-05 | -1.086E-06 | 6.874E-08 | -1.543E-09 |
| 9 | 11.038 | -1.008E-03 | -5.391E-06 | 2.114E-07 | -3.314E-08 | 1.342E-09 |
| 10 | 16.782 | -1.16E-03 | 3.797E-05 | -2.725E-06 | 1.164E-07 | -1.727E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.8176 | mm | 0.0673 | printed | TABLE-US-00017 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.21 the focal length is
  16.81 mm and the rays meet; with the printed ones it is 16.81 mm. These finer indices are those of
  common plastics and glasses with the same Abbe number, our choice.
