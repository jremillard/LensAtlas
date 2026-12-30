# Camera lens, 6 elements, 16.06 mm

- lens: US12007624B2/table-13
- source: US12007624B2
- example: Table 13, TABLE-US-00013 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16.06
- half_field_deg: 16
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by NINGBO SUNNY AUTOMOTIVE OPTECH CO., LTD from the patent "Optical lens assembly". It
has 6 elements and 4 aspheric surfaces. The focal length is 16.06 mm, with a half field of 16
degrees.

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
- Half field: 16 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 38.9373 | 4.0043 | 1.66 / 55.15 | element 1, asphere |
| 2 | 26.3933 | 3.5457 | air | asphere |
| 3 | infinity | 1 | air | stop |
| 4 | -34.3400 | 6.3057 | 1.63 / 35.02 | element 2 |
| 5 | 24.9839 | 5.9481 | 1.64 / 61.67 | element 3 |
| 6 | -24.9839 | 0.1 | air |  |
| 7 | 22.0182 | 8.3801 | 1.53 / 60.71 | element 4, asphere |
| 8 | -24.5845 | 0.1 | air | asphere |
| 9 | 10.2581 | 5.0007 | 1.72 / 50.59 | element 5 |
| 10 | 39.2369 | 1 | 1.79 / 24.59 | element 6 |
| 11 | 6.9667 | 3 | air |  |
| 12 | infinity | 0.95 | 1.52 / 64.21 | filter or cover glass |
| 13 | infinity | 5.0019 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -4.7283 | -7.9324E-05 | -2.2682E-07 | 1.3575E-09 | -2.8901E-11 | 1.8624E-13 |
| 2 | 1.1454 | -8.6828E-05 | -7.5943E-08 | 5.6449E-09 | -8.44E-11 | 6.5528E-13 |
| 7 | -1.3587 | -2.7444E-05 | -7.4029E-08 | -9.5866E-10 | 9.3217E-12 | -6.9403E-14 |
| 8 | 0.5546 | 1.8019E-05 | -1.1792E-07 | 2.4916E-10 | -1.7044E-12 | -2.1114E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.06 | mm | 0.0994 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.21 the focal length is
  15.97 mm and the rays meet; with the printed ones it is 15.97 mm. These finer indices are those of
  common plastics and glasses with the same Abbe number, our choice.
