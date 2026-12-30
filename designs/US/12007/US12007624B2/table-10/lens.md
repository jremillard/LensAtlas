# Camera lens, 6 elements, 16.31 mm

- lens: US12007624B2/table-10
- source: US12007624B2
- example: Table 10, TABLE-US-00010 in text.md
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
| 1 | 12.4843 | 3.812 | 1.81 / 41.00 | element 1, asphere |
| 2 | 10.0405 | 3.39 | air | asphere |
| 3 | infinity | 1.698 | air | stop |
| 4 | -36.0351 | 0.95 | 1.85 / 28.30 | element 2 |
| 5 | 24.7750 | 5.09 | 1.62 / 55.50 | element 3 |
| 6 | -17.7366 | 0.15 | air |  |
| 7 | 25.8358 | 5.62 | 1.59 / 61.20 | element 4, asphere |
| 8 | -15.3185 | 0.15 | air | asphere |
| 9 | 9.1487 | 5.16 | 1.50 / 64.00 | element 5 |
| 10 | 47.8223 | 0.95 | 1.63 / 30.70 | element 6 |
| 11 | 6.0200 | 3.5 | air |  |
| 12 | infinity | 0.95 | 1.52 / 64.17 | filter or cover glass |
| 13 | infinity | 4.1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -4.8739 | -4.321E-05 | -9.0268E-07 | -3.8833E-09 | -1.1919E-10 | 7.538E-13 |
| 2 | -1.3323 | -1.046E-04 | -1.4299E-06 | -8.5481E-09 | -3.3189E-10 | 5.3462E-12 |
| 7 | -0.6865 | -5.8408E-05 | -1.0418E-07 | 1.9624E-09 | -1.9554E-11 | 5.3093E-14 |
| 8 | 1.4328 | 1.1649E-05 | -2.1344E-08 | 2.4572E-09 | -1.8437E-11 | 7.5619E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.31 | mm | 0.119 | printed | TABLE-US-00010 or the text next to it |
| ih | image height of the chief ray, magnitude | 15.6 deg | 4.485 | mm | 0.0656 | printed | text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.17, 1.589 for 1.59 / 61.20
  the focal length is 16.24 mm and the rays meet; with the printed ones it is 16.2 mm. These finer
  indices are those of common plastics and glasses with the same Abbe number, our choice.
- Rays off the axis do not meet well with this table: at a third of the field they miss each other
  by 0.03 to 0.1 mm at f/2.4. The numbers are copied right, no single changed number or sign repairs
  it, and the other examples of the patent behave the same way. The cause is not known.
