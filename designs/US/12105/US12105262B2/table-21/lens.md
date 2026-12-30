# Camera lens, 5 elements, 16.6324 mm

- lens: US12105262B2/table-21
- source: US12105262B2
- example: Table 21, TABLE-US-00021 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16.6324
- half_field_deg: 16.1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by NINGBO SUNNY AUTOMOTIVE OPTECH CO., LTD from the patent "Optical lens assembly and
electronic device". It has 5 elements and 4 aspheric surfaces. The focal length is 16.6324 mm, with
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
| 1 | 8.5151 | 2 | 1.59 / 61.12 | element 1, asphere |
| 2 | 6.6702 | 1.4674 | air | asphere |
| 3 | infinity | 6.814 | air | stop |
| 4 | 37.1953 | 3.39 | 1.62 / 63.41 | element 2 |
| 5 | -14.2103 | 0.1 | air |  |
| 6 | 9.5300 | 3.27 | 1.62 / 63.41 | element 3 |
| 7 | -60.0000 | 3.611 | 1.73 / 28.31 | element 4 |
| 8 | 7.3110 | 2.4898 | air |  |
| 9 | 55.3400 | 4.412 | 1.69 / 31.08 | element 5, asphere |
| 10 | 39.0493 | 0.9335 | air | asphere |
| 11 | infinity | 1.05 | 1.52 / 64.21 | filter or cover glass |
| 12 | infinity | 1.9287 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 1.009 | -5.965E-04 | -8.283E-06 | -1.062E-07 | -4.229E-09 | -1.604E-11 |
| 2 | 0.326 | -6.704E-04 | -1.192E-05 | -9.022E-08 | -1.699E-08 | 3.355E-10 |
| 9 | 34 | -5.136E-04 | -1.8E-05 | 1.145E-06 | -8.131E-08 | 2.155E-09 |
| 10 | 71 | -5.99E-04 | -1.025E-05 | 5.818E-07 | -2.772E-08 | 4.048E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.6324 | mm | 0.0665 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.21 the focal length is
  16.65 mm and the rays meet; with the printed ones it is 16.65 mm. These finer indices are those of
  common plastics and glasses with the same Abbe number, our choice.
