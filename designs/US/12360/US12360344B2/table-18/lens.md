# Camera lens, 7 elements, 4.0183 mm

- lens: US12360344B2/table-18
- source: US12360344B2
- example: Example 9 (Table 18), in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.0183
- f_number: not given
- half_field_deg: 60
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by NINGBO SUNNY AUTOMOTIVE OPTECH CO., LTD from the patent "Optical lens and
electronic device". It has 7 elements and 6 aspheric surfaces. The focal length is 4.0183 mm, with a
half field of 60 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- F-number: not given in the text. No expected value depends on it. Use F/2 for drawings.
- Half field: 60 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.3796 | 1.2 | 1.59 / 61.16 | element 1, asphere |
| 2 | 1.8553 | 3.2873 | air | asphere |
| 3 | -6.9178 | 3.6344 | 1.69 / 49.23 | element 2 |
| 4 | -9.6411 | 1.3351 | air |  |
| 5 | infinity | 0.1 | air | stop |
| 6 | 5.3474 | 1.9765 | 1.62 / 60.37 | element 3 |
| 7 | -17.2394 | 0.8093 | air |  |
| 8 | 120 | 1 | 1.59 / 61.16 | element 4, asphere |
| 9 | 6.8901 | 0.1 | air | asphere |
| 10 | 5.8237 | 3.2696 | 1.5 / 81.59 | element 5 |
| 11 | -3.4047 | 1 | 1.85 / 23.79 | element 6 |
| 12 | -8.9146 | 0.7064 | air |  |
| 13 | 5.3848 | 1.4554 | 1.59 / 61.16 | element 7, asphere |
| 14 | 8.0591 | 0.4069 | air | asphere |
| 15 | infinity | 1.05 | 1.52 / 64.21 |  |
| 16 | infinity | 2.6734 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -1.1808 | -6.9706E-03 | 4.3652E-04 | -1.632E-05 | 3.4132E-07 | -3.1525E-09 | 3.0514E-12 |
| 2 | -0.652 | -1.291E-02 | 5.1764E-04 | -3.7246E-06 | -2.5544E-06 | 2.7265E-09 | 2.4055E-09 |
| 8 | -99 | -1.6697E-03 | 1.2784E-04 | -1.893E-05 | 8.4212E-07 | -3.7826E-09 | -5.1172E-10 |
| 9 | 2.2552 | -1.7364E-03 | 1.7735E-04 | -1.6706E-05 | 3.6523E-07 | -7.035E-09 | 1.4336E-10 |
| 13 | -1.2 | -1.7521E-03 | -7.697E-06 | -3.0484E-06 | -1.701E-07 | 1.682E-09 | -1.4363E-10 |
| 14 | 0.2328 | -1.9796E-03 | 1.3886E-05 | -8.1978E-06 | 1.257E-07 | 1.8044E-09 | -2.5365E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.0183 | mm | 0.02 | printed | text of the example, in text.md |

## Printed but not compared

- Half of the picture diagonal: 4.092 mm.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
