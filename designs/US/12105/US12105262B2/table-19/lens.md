# Camera lens, 5 elements, 14.998 mm

- lens: US12105262B2/table-19
- source: US12105262B2
- example: Table 19, TABLE-US-00019 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 14.998
- half_field_deg: 16.1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by NINGBO SUNNY AUTOMOTIVE OPTECH CO., LTD from the patent "Optical lens assembly and
electronic device". It has 5 elements and 4 aspheric surfaces. The focal length is 14.998 mm, with a
half field of 16.1 degrees.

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
| 1 | 9.5243 | 2.2269 | 1.60 / 60.63 | element 1, asphere |
| 2 | 6.8709 | 2.0045 | air | asphere |
| 3 | infinity | 5.0315 | air | stop |
| 4 | 10.6992 | 2.9685 | 1.62 / 63.41 | element 2 |
| 5 | 59.6242 | 1.148 | air |  |
| 6 | 10.5775 | 4.237 | 1.62 / 63.88 | element 3 |
| 7 | -13.6655 | 3.7994 | 1.73 / 28.31 | element 4 |
| 8 | 99.9870 | 2.1659 | air |  |
| 9 | -27.4470 | 4.3991 | 1.69 / 31 | element 5, asphere |
| 10 | 50.4412 | 0.5941 | air | asphere |
| 11 | infinity | 1.05 | 1.52 / 64.21 | filter or cover glass |
| 12 | infinity | 1.5084 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0.815 | -6.459E-04 | -5.056E-06 | -3.758E-09 | 2.225E-09 | -9.047E-11 |
| 2 | 0.149 | -9.153E-04 | -8.228E-06 | 1.335E-08 | 4.669E-09 | -3.13E-10 |
| 9 | -4.667 | -1.885E-03 | -8.22E-06 | 1.75E-06 | -1.099E-07 | 3.997E-09 |
| 10 | -7.876 | -1.707E-04 | -7.27E-05 | 5.164E-06 | -1.965E-07 | 2.063E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 14.998 | mm | 0.06 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.21 the focal length is
  15.01 mm and the rays meet; with the printed ones it is 15.01 mm. These finer indices are those of
  common plastics and glasses with the same Abbe number, our choice.
