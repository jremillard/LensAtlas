# Camera lens, 5 elements, 15.9306 mm

- lens: US12105262B2/table-13
- source: US12105262B2
- example: Table 13, TABLE-US-00013 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 15.9306
- half_field_deg: 16.1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by NINGBO SUNNY AUTOMOTIVE OPTECH CO., LTD from the patent "Optical lens assembly and
electronic device". It has 5 elements and 4 aspheric surfaces. The focal length is 15.9306 mm, with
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
| 1 | 8.8164 | 2.3276 | 1.53 / 60.47 | element 1, asphere |
| 2 | 6.8556 | 1.3133 | air | asphere |
| 3 | infinity | 5.1329 | air | stop |
| 4 | 45.4639 | 4.6157 | 1.62 / 63.41 | element 2 |
| 5 | -13.4185 | 0.1 | air |  |
| 6 | 9.4441 | 3.2218 | 1.64 / 60.21 | element 3 |
| 7 | -38.3398 | 3.6207 | 1.73 / 28.31 | element 4 |
| 8 | 8.3610 | 2.5338 | air |  |
| 9 | -79.0868 | 5.3552 | 1.69 / 31.08 | element 5, asphere |
| 10 | 83.2104 | 0.8558 | air | asphere |
| 11 | infinity | 1.05 | 1.52 / 64.21 | filter or cover glass |
| 12 | infinity | 0.5243 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0.977 | -6.034E-04 | -9.035E-06 | -7.674E-08 | -1.465E-09 | -5.151E-11 |
| 2 | 0.302 | -6.981E-04 | -1.309E-05 | 1.753E-08 | -1.438E-08 | 7.641E-11 |
| 9 | -36 | -5.213E-04 | -7.54E-06 | 1.559E-06 | -9.919E-08 | 2.828E-09 |
| 10 | 99.217 | -4.031E-04 | 1.231E-05 | 3.37E-07 | -1.39E-08 | 5.553E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 15.9306 | mm | 0.0637 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.21 the focal length is
  15.91 mm and the rays meet; with the printed ones it is 15.91 mm. These finer indices are those of
  common plastics and glasses with the same Abbe number, our choice.
