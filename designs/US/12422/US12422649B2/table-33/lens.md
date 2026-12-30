# Camera lens, 5 elements, 16.632 mm

- lens: US12422649B2/table-33
- source: US12422649B2
- example: Table 33, TABLE-US-00033 in text.md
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
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 15.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -9.5055 | 2.5773 | 1.64 / 55.47 | element 1, asphere |
| 2 | -11.4787 | -0.4026 | air | asphere |
| 3 | 36.0534 | 2.5237 | 1.62 / 63.41 | element 2 |
| 4 | -14.8715 | 0.1229 | air |  |
| 5 | 10.1469 | 3.529 | 1.62 / 63.41 | element 3 |
| 6 | -24.5102 | 2.5312 | 1.67 / 32.18 | element 4 |
| 7 | 6.9964 | 2.635 | air |  |
| 8 | -75.5511 | 4.3567 | 1.74 / 28.25 | element 5, asphere |
| 9 | -246.5983 | 1.0087 | air | asphere |
| 10 | infinity | 1.05 | 1.52 / 64.21 | filter or cover glass |
| 11 | infinity | 3.5664 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 1.1556 | 2.2647E-04 | 9.1918E-06 | 6.857E-08 | 3.3074E-09 | -4.1232E-11 |
| 2 | 0.3357 | 1.7024E-04 | 5.4228E-06 | -3.4714E-08 | 3.6235E-09 | -6.089E-11 |
| 8 | -68.3375 | -1.9147E-04 | -1.0386E-06 | -6.1328E-07 | 3.6869E-08 | -8.2564E-10 |
| 9 | -200 | 6.119E-05 | -7.8046E-07 | -3.3757E-07 | 2.1435E-08 | -3.7813E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.632 | mm | 0.128 | printed | TABLE-US-00033 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals, so the focal length that follows from the table
  (16.75 mm) can differ a little from the printed one.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 4, 5, 6, 7,
  8, 9, 10, 11, 12.
