# Camera lens, 6 elements, 16.55 mm

- lens: US12007624B2/table-1
- source: US12007624B2
- example: Table 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16.55
- half_field_deg: 15.6
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by NINGBO SUNNY AUTOMOTIVE OPTECH CO., LTD from the patent "Optical lens assembly". It
has 6 elements and 4 aspheric surfaces. The focal length is 16.55 mm, with a half field of 15.6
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
| 1 | 15.4959 | 4.986 | 1.81 / 32.00 | element 1, asphere |
| 2 | 13.3889 | 2.8819 | air | asphere |
| 3 | infinity | 3.3938 | air | stop |
| 4 | -23.8787 | 0.9 | 1.85 / 32.30 | element 2 |
| 5 | 42.0103 | 4.7316 | 1.62 / 54.00 | element 3 |
| 6 | -13.5653 | 0.15 | air |  |
| 7 | 23.1403 | 4.0529 | 1.59 / 61.20 | element 4, asphere |
| 8 | -21.6504 | 0.15 | air | asphere |
| 9 | 9.0342 | 3.7397 | 1.50 / 65.00 | element 5 |
| 10 | 28.6906 | 2.2803 | 1.64 / 35.70 | element 6 |
| 11 | 5.9845 | 3.5 | air |  |
| 12 | infinity | 0.95 | 1.52 / 64.17 | filter or cover glass |
| 13 | infinity | 3.4969 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -1.2528 | -1.9487E-05 | -2.6375E-07 | -2.4481E-09 | -3.1091E-11 | -5.3115E-14 |
| 2 | 0.1072 | 1.2436E-05 | 1.3728E-07 | -4.3608E-09 | -1.3093E-10 | 0 |
| 7 | -1.7194 | -4.8597E-05 | -1.2513E-07 | -5.9151E-09 | 1.3829E-10 | -9.0245E-13 |
| 8 | 4.479 | 4.5741E-07 | -6.9083E-08 | -1.5E-09 | 8.2123E-11 | -5.6514E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.55 | mm | 0.157 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 15.6 deg | 4.58 | mm | 0.0458 | printed | text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals, so the focal length that follows from the table
  (16.41 mm) can differ a little from the printed one.
- Rays off the axis do not meet well with this table: at a third of the field they miss each other
  by 0.03 to 0.1 mm at f/2.4. The numbers are copied right, no single changed number or sign repairs
  it, and the other examples of the patent behave the same way. The cause is not known.
