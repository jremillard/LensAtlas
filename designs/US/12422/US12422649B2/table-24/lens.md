# Camera lens, 5 elements, 16.632 mm

- lens: US12422649B2/table-24
- source: US12422649B2
- example: Table 24, TABLE-US-00024 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16.632
- half_field_deg: 15.6
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by NINGBO SUNNY AUTOMOTIVE OPTECH CO., LTD from the patent "Optical lens assembly and
imaging device including five lenses of −++−+, +++−+, −++−− or −+−+− refractive powers". It has 5
elements and 4 aspheric surfaces. The focal length is 16.632 mm, with a half field of 15.6 degrees.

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
- Half field: 15.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.3950 | 1.8958 | 1.59 / 55.41 | element 1, asphere |
| 2 | 6.3181 | 1.9445 | air | asphere |
| 3 | infinity | 4.7599 | air | stop |
| 4 | 22.6107 | 3.1507 | 1.62 / 63.04 | element 2 |
| 5 | -14.8456 | 0.1 | air |  |
| 6 | 7.6717 | 3.3101 | 1.64 / 55.19 | element 3 |
| 7 | -50.2952 | 1.8692 | 1.76 / 27.65 | element 4 |
| 8 | 6.6928 | 1.7942 | air |  |
| 9 | -14.9853 | 5.0042 | 1.69 / 31.08 | element 5, asphere |
| 10 | -19.8862 | 1 | air | asphere |
| 11 | infinity | 0.55 | 1.52 / 64.21 | filter or cover glass |
| 12 | infinity | 3.1103 | air |  |
| 13 | infinity | 0.5 | 1.52 / 64.21 | filter or cover glass |
| 14 | infinity | 0.125 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -0.1226 | -9.3075E-04 | -1.1729E-05 | 3.4568E-07 | -1.0454E-08 | 1.9249E-10 |
| 2 | -0.025 | -1.4403E-03 | -1.9229E-05 | 8.6547E-07 | -3.5577E-08 | 6.1229E-10 |
| 9 | 1.1787 | -9.8037E-04 | 3.1404E-07 | -1.8226E-06 | 2.1966E-07 | -6.3914E-09 |
| 10 | -1.5195E+00 | -5.4474E-04 | 4.1466E-06 | 7.5017E-08 | 1.3295E-08 | -3.7659E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.632 | mm | 0.0665 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.21 the focal length is
  16.63 mm and the rays meet; with the printed ones it is 16.63 mm. These finer indices are those of
  common plastics and glasses with the same Abbe number, our choice.
