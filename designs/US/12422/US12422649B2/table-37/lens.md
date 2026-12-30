# Camera lens, 5 elements, 16.276 mm

- lens: US12422649B2/table-37
- source: US12422649B2
- example: Table 37, TABLE-US-00037 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16.276
- half_field_deg: 15.6
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by NINGBO SUNNY AUTOMOTIVE OPTECH CO., LTD from the patent "Optical lens assembly and
imaging device including five lenses of −++−+, +++−+, −++−− or −+−+− refractive powers". It has 5
elements and 4 aspheric surfaces. The focal length is 16.276 mm, with a half field of 15.6 degrees.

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
| 1 | -10.7488 | 2.9733 | 1.74 / 44.90 | element 1, asphere |
| 2 | -12.8647 | -0.4026 | air | asphere |
| 3 | -150.0000 | 3 | 1.60 / 60.63 | element 2 |
| 4 | -10.1586 | 0.3908 | air |  |
| 5 | 10.3575 | 3.7877 | 1.62 / 63.41 | element 3 |
| 6 | -18.8635 | 2.5381 | 1.67 / 32.18 | element 4 |
| 7 | 5.9409 | 4.141 | air |  |
| 8 | 15.5613 | 3.5281 | 1.75 / 35.02 | element 5, asphere |
| 9 | 22.2277 | 0.6389 | air | asphere |
| 10 | infinity | 1.05 | 1.52 / 64.21 | filter or cover glass |
| 11 | infinity | 3.1538 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -0.2067 | 3.0421E-04 | 1.016E-05 | -5.0428E-08 | 9.5409E-10 | -3.4494E-11 |
| 2 | -2.093 | 3.0023E-04 | 7.2448E-06 | 2.6079E-08 | 8.1206E-10 | 4.8022E-12 |
| 8 | 4.5363 | 2.4654E-04 | 1.2168E-06 | 1.9132E-07 | -9.8778E-09 | 2.2207E-10 |
| 9 | 20.3948 | 3.3386E-04 | 1.5573E-06 | 1.0879E-07 | -7.3063E-10 | -2.6058E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.276 | mm | 0.0651 | printed | TABLE-US-00037 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.21 the focal length is
  16.22 mm and the rays meet; with the printed ones it is 16.22 mm. These finer indices are those of
  common plastics and glasses with the same Abbe number, our choice.
- The conic constants of the table are 1 + K in the formula used here: 1 is taken off. Only so do
  the rays meet.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 4, 5, 6, 7,
  8, 9, 10, 11, 12.
