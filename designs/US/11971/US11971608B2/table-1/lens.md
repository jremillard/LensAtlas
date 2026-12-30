# Camera lens, 7 elements, 8.17 mm

- lens: US11971608B2/table-1
- source: US11971608B2
- example: Table 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.17
- half_field_deg: 34.4
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by NINGBO SUNNY AUTOMOTIVE OPTECH CO., LTD from the patent "Optical lens assembly". It
has 7 elements and 4 aspheric surfaces. The focal length is 8.17 mm, with a half field of 34.4
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 34.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.7600 | 1.6 | 1.81 / 41.00 | element 1, asphere |
| 2 | 3.8500 | 7.6 | air | asphere |
| 3 | -9.3300 | 2.43 | 1.49 / 70.42 | element 2 |
| 4 | -51.4000 | 3.7 | 1.88 / 40.81 | element 3 |
| 5 | -18.2000 | 0.6 | air |  |
| 6 | infinity | -0.2 | air | stop |
| 7 | 15.7000 | 3.1 | 1.62 / 63.41 | element 4 |
| 8 | -26.0000 | 0.2 | air |  |
| 9 | 11.5000 | 3.8 | 1.62 / 63.41 | element 5, asphere |
| 10 | -19.9000 | 2.2 | 1.76 / 27.55 | element 6 |
| 11 | 6.0000 | 3 | 1.74 / 49.34 | element 7 |
| 12 | 42.4000 | 2.7 | air | asphere |
| 13 | infinity | 0.55 | 1.52 / 64.21 | filter or cover glass |
| 14 | infinity | 2.5 | air |  |
| 15 | infinity | 0.4 | 1.52 / 64.21 | filter or cover glass |
| 16 | infinity | 1.1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -2.942 | 8.348E-04 | -5.3243E-05 | 1.1923E-06 | -1.3009E-08 | 2.7958E-11 |
| 2 | -1.8385 | 1.5784E-03 | -9.2271E-05 | 2.772E-06 | -3.609E-08 | 4.2503E-10 |
| 9 | 0.1271 | 1.287E-05 | 1.1325E-07 | -6.5153E-09 | 2.4474E-10 | -5.7789E-12 |
| 12 | 63.8852 | 4.1496E-04 | 4.5565E-06 | -2.5358E-07 | 2.1886E-08 | -6.2819E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.17 | mm | 0.125 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 34.4 deg | 4.57 | mm | 0.0457 | printed | text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals, so the focal length that follows from the table
  (8.285 mm) can differ a little from the printed one.
