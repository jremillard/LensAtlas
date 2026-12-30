# Camera lens, 6 elements, 16.31 mm

- lens: US12007624B2/table-7
- source: US12007624B2
- example: Table 7, TABLE-US-00007 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16.31
- half_field_deg: 15.6
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by NINGBO SUNNY AUTOMOTIVE OPTECH CO., LTD from the patent "Optical lens assembly". It
has 6 elements and 4 aspheric surfaces. The focal length is 16.31 mm, with a half field of 15.6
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
- Half field: 15.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.5436 | 3.7869 | 1.81 / 41.00 | element 1, asphere |
| 2 | 9.9300 | 3.4294 | air | asphere |
| 3 | infinity | 1.7586 | air | stop |
| 4 | -39.7055 | 0.95 | 1.85 / 23.00 | element 2 |
| 5 | 24.4760 | 5.0672 | 1.62 / 57.00 | element 3 |
| 6 | -17.9424 | 0.15 | air |  |
| 7 | 25.3715 | 5.4673 | 1.59 / 55.00 | element 4, asphere |
| 8 | -15.5242 | 0.15 | air | asphere |
| 9 | 9.3452 | 5.2608 | 1.50 / 61.00 | element 5 |
| 10 | 55.3539 | 0.95 | 1.63 / 35.70 | element 6 |
| 11 | 6.0617 | 3.5 | air |  |
| 12 | infinity | 0.95 | 1.52 / 64.17 | filter or cover glass |
| 13 | infinity | 3.6102 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -2.9421 | -2.7746E-05 | -9.5168E-07 | -6.1404E-09 | -8.5528E-11 | 6.4854E-13 |
| 2 | -3.3719 | -2.4279E-05 | -1.4894E-06 | -1.8092E-08 | -8.8118E-11 | 3.62E-12 |
| 7 | -0.417 | -8.6229E-05 | -8.9364E-08 | 1.6333E-09 | -1.6762E-11 | 4.3791E-14 |
| 8 | 0.0049 | 8.5305E-05 | 1.4644E-08 | 1.9477E-09 | -1.2161E-11 | 5.134E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.31 | mm | 0.11 | printed | TABLE-US-00007 or the text next to it |
| ih | image height of the chief ray, magnitude | 15.6 deg | 4.52 | mm | 0.0452 | printed | text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.17 the focal length is
  16.21 mm and the rays meet; with the printed ones it is 16.21 mm. These finer indices are those of
  common plastics and glasses with the same Abbe number, our choice.
- Rays off the axis do not meet well with this table: at a third of the field they miss each other
  by 0.03 to 0.1 mm at f/2.4. The numbers are copied right, no single changed number or sign repairs
  it, and the other examples of the patent behave the same way. The cause is not known.
