# Camera lens, 7 elements, 2.2476 mm

- lens: US12443010B2/table-28
- source: US12443010B2
- example: Table 28, TABLE-US-00028 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.2476
- half_field_deg: 105.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by NINGBO SUNNY AUTOMOTIVE OPTECH CO., LTD. from the patent "Optical lens assembly and
imaging device including seven lenses of −−−++−+ or −−−+−++ refractive powers". It has 7 elements
and 6 aspheric surfaces. The focal length is 2.2476 mm, with a half field of 105.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 105.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.0800 | 1.1 | 1.77 / 49.61 | element 1 |
| 2 | 5.8080 | 3.4645 | air |  |
| 3 | 21.2900 | 0.92 | 1.69 / 55.57 | element 2 |
| 4 | 3.4840 | 3.481 | air |  |
| 5 | -4.3273 | 2.39 | 1.59 / 61.12 | element 3, asphere |
| 6 | -70.4100 | 0.25 | air | asphere |
| 7 | 4.1000 | 3.232 | 1.74 / 49.36 | element 4, asphere |
| 8 | -21.6971 | 0.0181 | air | asphere |
| 9 | infinity | 0.3509 | air | stop |
| 10 | 4.3730 | 3.41 | 1.50 / 81.59 | element 5 |
| 11 | -2.7057 | 0.71 | 1.77 / 25.62 | element 6 |
| 12 | 8.8400 | 0.4208 | air |  |
| 13 | 7.4830 | 2.55 | 1.56 / 61.12 | element 7, asphere |
| 14 | -4.6658 | 0.1481 | air | asphere |
| 15 | infinity | 0.55 | 1.52 / 64.21 | filter or cover glass |
| 16 | infinity | 2.8222 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 5 | -7.2 | -8.2445E-03 | 8.5747E-04 | -9.6265E-05 | 7.2569E-06 | -1.7582E-06 |
| 6 | 182.2 | -3.9478E-04 | 1.9495E-05 | 6.4909E-06 | -5.2342E-07 | 3.4039E-08 |
| 7 | -0.65 | 1.4043E-04 | 1.2451E-04 | 8.1853E-06 | -9.1393E-07 | 1.1089E-07 |
| 8 | -200 | 1.3994E-03 | 4.7349E-04 | -1.9176E-05 | 8.6092E-07 | 1.0239E-06 |
| 13 | -8.0877 | -2.1965E-03 | 8.4767E-05 | 2.6707E-05 | -4.0491E-06 | 2.0031E-07 |
| 14 | 0.0193 | 7.4617E-04 | -9.883E-05 | 3.5837E-05 | -4.5496E-06 | 2.8535E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.2476 | mm | 0.018 | printed | TABLE-US-00028 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.497 for 1.50 / 81.59, 1.517 for 1.52 / 64.21
  the focal length is 2.245 mm and the rays meet; with the printed ones it is 2.23 mm. These finer
  indices are those of common plastics and glasses with the same Abbe number, our choice.
