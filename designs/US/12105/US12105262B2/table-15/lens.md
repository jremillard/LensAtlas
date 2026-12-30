# Camera lens, 5 elements, 17.9628 mm

- lens: US12105262B2/table-15
- source: US12105262B2
- example: Table 15, TABLE-US-00015 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 17.9628
- half_field_deg: 16.1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by NINGBO SUNNY AUTOMOTIVE OPTECH CO., LTD from the patent "Optical lens assembly and
electronic device". It has 5 elements and 4 aspheric surfaces. The focal length is 17.9628 mm, with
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
| 1 | 7.7958 | 2.2704 | 1.53 / 60.47 | element 1, asphere |
| 2 | 5.9116 | 1.7467 | air | asphere |
| 3 | infinity | 4.701 | air | stop |
| 4 | 38.4573 | 4.3977 | 1.62 / 63.41 | element 2 |
| 5 | -13.2139 | 0.0913 | air |  |
| 6 | 9.2253 | 3.6322 | 1.59 / 61.25 | element 3 |
| 7 | -33.7254 | 3.5594 | 1.74 / 28.29 | element 4 |
| 8 | 6.5423 | 2.3009 | air |  |
| 9 | 84.2092 | 5.0193 | 1.69 / 31.08 | element 5, asphere |
| 10 | -99.0279 | 0.5847 | air | asphere |
| 11 | infinity | 1.05 | 1.52 / 64.21 | filter or cover glass |
| 12 | infinity | 2.3916 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0.776 | -6.638E-04 | -1.364E-05 | -1.37E-07 | 1.889E-09 | -2.214E-10 |
| 2 | 0.183 | -8.548E-04 | -2.273E-05 | -2.557E-07 | -1.674E-09 | -3.297E-10 |
| 9 | 41.137 | -4.531E-04 | -3.009E-05 | 3.328E-06 | -2.299E-07 | 5.24E-09 |
| 10 | -10 | -7.443E-04 | 7.032E-07 | -1.73E-07 | 1.228E-09 | 7.741E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 17.9628 | mm | 0.14 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.21, 1.589 for 1.59 / 61.25
  the focal length is 17.88 mm and the rays meet; with the printed ones it is 17.83 mm. These finer
  indices are those of common plastics and glasses with the same Abbe number, our choice.
