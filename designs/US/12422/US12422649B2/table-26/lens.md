# Camera lens, 5 elements, 14.951 mm

- lens: US12422649B2/table-26
- source: US12422649B2
- example: Table 26, TABLE-US-00026 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 14.951
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by NINGBO SUNNY AUTOMOTIVE OPTECH CO., LTD from the patent "Optical lens assembly and
imaging device including five lenses of −++−+, +++−+, −++−− or −+−+− refractive powers". It has 5
elements and 4 aspheric surfaces. The focal length is 14.951 mm.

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
- Field: not given.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.1342 | 1.9323 | 1.55 / 57.53 | element 1, asphere |
| 2 | 8.5121 | 1.9601 | air | asphere |
| 3 | 10.7852 | 4.4772 | 1.63 / 66.82 | element 2, asphere |
| 4 | -14.3149 | 0.1 | air | asphere |
| 5 | 28.9920 | 3.1828 | 1.62 / 74.77 | element 3 |
| 6 | -12.0265 | 2.0968 | 1.67 / 32.18 | element 4 |
| 7 | 6.2599 | 0.8561 | air |  |
| 8 | 8.6319 | 4.5779 | 1.84 / 29.03 | element 5 |
| 9 | 10.0612 | 1 | air |  |
| 10 | infinity | 0.55 | 1.52 / 64.21 | filter or cover glass |
| 11 | infinity | 1.8764 | air |  |
| 12 | infinity | 0.5 | 1.52 / 64.21 | filter or cover glass |
| 13 | infinity | 0.125 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -8.3387 | 1.1188E-04 | -2.5878E-05 | 6.6601E-07 | -1.9024E-08 | 2.9249E-10 |
| 2 | -0.4497 | -7.2148E-04 | -9.4785E-06 | 2.4955E-07 | -1.0095E-08 | 2.2587E-10 |
| 3 | -0.0386 | -8.9677E-05 | 2.144E-07 | -1.8017E-08 | 6.869E-10 | -5.078E-12 |
| 4 | -1.261 | 1.6358E-04 | 4.7916E-08 | -1.2747E-08 | 7.1537E-10 | -5.9593E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 14.951 | mm | 0.0598 | printed | TABLE-US-00026 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals, so the focal length that follows from the table
  (14.94 mm) can differ a little from the printed one.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 4, 5, 6, 7,
  8, 9, 10, 11, 12, 13, 14.
