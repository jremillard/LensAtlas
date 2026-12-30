# Camera lens, 5 elements, 15.618 mm

- lens: US12422649B2/table-35
- source: US12422649B2
- example: Table 35, TABLE-US-00035 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 15.618
- half_field_deg: 15
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by NINGBO SUNNY AUTOMOTIVE OPTECH CO., LTD from the patent "Optical lens assembly and
imaging device including five lenses of −++−+, +++−+, −++−− or −+−+− refractive powers". It has 5
elements and 4 aspheric surfaces. The focal length is 15.618 mm, with a half field of 15 degrees.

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
- Half field: 15 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -47.5994 | 2.8826 | 1.59 / 61.16 | element 1, asphere |
| 2 | -52.7269 | 0.5 | air | asphere |
| 3 | 16.5369 | 2.637 | 1.62 / 60.37 | element 2 |
| 4 | -12.5699 | 0.5 | air |  |
| 5 | -14.4792 | 1.9289 | 1.65 / 33.84 | element 3 |
| 6 | 7.2294 | 4.533 | 1.72 / 47.92 | element 4 |
| 7 | -19.2769 | 2.4498 | air |  |
| 8 | 13.5148 | 2.97 | 1.60 / 60.63 | element 5, asphere |
| 9 | 5.3000 | 1.5127 | air | asphere |
| 10 | infinity | 1.05 | 1.52 / 64.21 | filter or cover glass |
| 11 | infinity | 3.2098 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 71.6939 | -4.9603E-04 | 1.5165E-06 | -4.7359E-08 | 5.9392E-09 | -3.4119E-11 |
| 2 | 99 | -3.1818E-04 | 4.598E-06 | 1.5661E-07 | -4.4997E-09 | 2.2727E-10 |
| 8 | 5.3926 | -1.696E-03 | -1.4345E-05 | -5.267E-07 | 4.0181E-08 | -1.3345E-09 |
| 9 | 0.0413 | -1.9489E-03 | -1.5998E-05 | -7.3128E-07 | 8.1147E-08 | -3.7743E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 15.618 | mm | 0.0625 | printed | TABLE-US-00035 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.21, 1.589 for 1.59 / 61.16
  the focal length is 15.62 mm and the rays meet; with the printed ones it is 15.62 mm. These finer
  indices are those of common plastics and glasses with the same Abbe number, our choice.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 4, 5, 6, 7,
  8, 9, 10, 11, 12.
