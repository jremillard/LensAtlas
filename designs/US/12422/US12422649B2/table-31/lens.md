# Camera lens, 5 elements, 13.972 mm

- lens: US12422649B2/table-31
- source: US12422649B2
- example: Table 31, TABLE-US-00031 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 13.972
- half_field_deg: 15
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by NINGBO SUNNY AUTOMOTIVE OPTECH CO., LTD from the patent "Optical lens assembly and
imaging device including five lenses of −++−+, +++−+, −++−− or −+−+− refractive powers". It has 5
elements and 4 aspheric surfaces. The focal length is 13.972 mm, with a half field of 15 degrees.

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
- Half field: 15 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -9.4041 | 2 | 1.59 / 61.25 | element 1, asphere |
| 2 | -11.3007 | -0.4026 | air | asphere |
| 3 | infinity | 5.9546 | air | stop |
| 4 | 28.1420 | 3.33 | 1.62 / 63.41 | element 2 |
| 5 | -17.4580 | 0.1 | air |  |
| 6 | 9.9700 | 3.61 | 1.62 / 63.41 | element 3 |
| 7 | -23.3900 | 2.5 | 1.67 / 32.18 | element 4 |
| 8 | 7.0000 | 2.6432 | air |  |
| 9 | 19.9963 | 4.4 | 1.69 / 31.18 | element 5, asphere |
| 10 | 31.2574 | 1 | air | asphere |
| 11 | infinity | 1.05 | 1.52 / 64.21 | filter or cover glass |
| 12 | infinity | 1.7744 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 1.1417 | 2.2659E-04 | 8.1071E-06 | 5.7623E-08 | 1.4335E-09 | 3.1912E-11 |
| 2 | 0.4248 | 1.5838E-04 | 5.3593E-06 | -4.6926E-08 | 3.5064E-09 | -6.482E-11 |
| 9 | 16.9736 | -2.9068E-04 | -9.2706E-06 | -6.8221E-07 | 3.812E-08 | -1.7576E-09 |
| 10 | 4.2919E+01 | -1.5483E-04 | -1.5656E-05 | -3.0863E-07 | 1.1839E-08 | -1.2314E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 13.972 | mm | 0.184 | printed | TABLE-US-00031 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals, so the focal length that follows from the table
  (13.8 mm) can differ a little from the printed one.
