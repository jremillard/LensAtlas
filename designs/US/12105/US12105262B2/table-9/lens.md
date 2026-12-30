# Camera lens, 5 elements, 16.1682 mm

- lens: US12105262B2/table-9
- source: US12105262B2
- example: Table 9, TABLE-US-00009 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16.1682
- half_field_deg: 15.6
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by NINGBO SUNNY AUTOMOTIVE OPTECH CO., LTD from the patent "Optical lens assembly and
electronic device". It has 5 elements and 4 aspheric surfaces. The focal length is 16.1682 mm, with
a half field of 15.6 degrees.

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
| 1 | -10.9072 | 2.4962 | 1.59 / 61.17 | element 1, asphere |
| 2 | -13.8437 | 0.0365 | air | asphere |
| 3 | infinity | 4.8271 | air | stop |
| 4 | 25.8416 | 2.9648 | 1.61 / 66.66 | element 2 |
| 5 | -13.7344 | 0.1 | air |  |
| 6 | 7.8967 | 3.1069 | 1.64 / 49.46 | element 3 |
| 7 | -103.9180 | 1.7992 | 1.76 / 27.55 | element 4 |
| 8 | 5.0453 | 1.7333 | air |  |
| 9 | -54.5695 | 5.0011 | 1.72 / 31.71 | element 5, asphere |
| 10 | -27.4251 | 2.7376 | air | asphere |
| 11 | infinity | 0.55 | 1.52 / 64.21 | filter or cover glass |
| 12 | infinity | 2 | air |  |
| 13 | infinity | 0.5 | 1.52 / 64.21 | filter or cover glass |
| 14 | infinity | 0.5509 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0.0002 | 1.4619E-04 | 6.643E-06 | -7.1023E-08 | 4.109E-09 | -9.6544E-11 |
| 2 | -0.1099 | 2.5803E-04 | 6.6405E-06 | -1.0307E-07 | 6.7656E-09 | -1.1955E-10 |
| 9 | -86.55 | -2.9169E-04 | 4.4067E-06 | -2.7553E-06 | 2.3171E-07 | -9.0968E-09 |
| 10 | -14.1873 | -2.0187E-04 | -7.3405E-06 | -1.5609E-07 | 9.2933E-09 | -3.5692E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.1682 | mm | 0.0647 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.21, 1.589 for 1.59 / 61.17
  the focal length is 16.23 mm and the rays meet; with the printed ones it is 16.23 mm. These finer
  indices are those of common plastics and glasses with the same Abbe number, our choice.
