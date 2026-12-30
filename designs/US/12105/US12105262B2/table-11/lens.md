# Camera lens, 5 elements, 16.419 mm

- lens: US12105262B2/table-11
- source: US12105262B2
- example: Table 11, TABLE-US-00011 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16.419
- half_field_deg: 16.1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by NINGBO SUNNY AUTOMOTIVE OPTECH CO., LTD from the patent "Optical lens assembly and
electronic device". It has 5 elements and 4 aspheric surfaces. The focal length is 16.419 mm, with a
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
| 1 | 8.5151 | 2 | 1.59 / 61.12 | element 1, asphere |
| 2 | 6.7016 | 1.4674 | air | asphere |
| 3 | infinity | 6.814 | air | stop |
| 4 | 38.6000 | 3.9 | 1.62 / 63.41 | element 2 |
| 5 | -13.8970 | 0.1 | air |  |
| 6 | 9.5300 | 3.27 | 1.62 / 63.41 | element 3 |
| 7 | -57.6400 | 3.6 | 1.73 / 28.31 | element 4 |
| 8 | 7.2000 | 2.6144 | air |  |
| 9 | 47.3541 | 4.49 | 1.68 / 31.08 | element 5, asphere |
| 10 | 37.8246 | 1 | air | asphere |
| 11 | infinity | 1.05 | 1.52 / 64.21 | filter or cover glass |
| 12 | infinity | 1.2548 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 1.009 | -5.525E-04 | -8.772E-06 | -1.071E-07 | -4.434E-09 | -3.056E-11 |
| 2 | 0.329 | -6.123E-04 | -1.503E-05 | -1.105E-07 | -1.837E-08 | 3.377E-10 |
| 9 | 8.133 | -5.36E-04 | -1.696E-05 | 1.177E-06 | -8.28E-08 | 1.378E-09 |
| 10 | 20.075 | -7.785E-04 | -9.9E-06 | 5.759E-07 | -2.632E-08 | 5.456E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.419 | mm | 0.0711 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.21 the focal length is
  16.49 mm and the rays meet; with the printed ones it is 16.49 mm. These finer indices are those of
  common plastics and glasses with the same Abbe number, our choice.
