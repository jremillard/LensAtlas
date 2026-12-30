# Camera lens, 7 elements, 8.48 mm

- lens: US11971608B2/table-10
- source: US11971608B2
- example: Table 10, TABLE-US-00010 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.48
- half_field_deg: 34
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by NINGBO SUNNY AUTOMOTIVE OPTECH CO., LTD from the patent "Optical lens assembly". It
has 7 elements and 4 aspheric surfaces. The focal length is 8.48 mm, with a half field of 34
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
- Half field: 34 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.5700 | 1.74 | 1.81 / 41.00 | element 1, asphere |
| 2 | 3.5000 | 6.9 | air | asphere |
| 3 | 80.0000 | 0.95 | 1.49 / 70.42 | element 2 |
| 4 | 11.2000 | 1.54 | 1.88 / 40.81 | element 3 |
| 5 | 20.3000 | 3.6 | air |  |
| 6 | infinity | 1.48 | air | stop |
| 7 | 25.3000 | 2 | 1.62 / 63.41 | element 4 |
| 8 | -15.3000 | 0.2 | air |  |
| 9 | 10.0000 | 3.9 | 1.62 / 63.41 | element 5, asphere |
| 10 | -37.5000 | 2.1 | 1.76 / 27.55 | element 6 |
| 11 | 5.8000 | 3.3 | 1.74 / 49.34 | element 7 |
| 12 | 35.2000 | 2.7 | air | asphere |
| 13 | infinity | 0.55 | 1.52 / 64.21 | filter or cover glass |
| 14 | infinity | 2.5 | air |  |
| 15 | infinity | 0.4 | 1.52 / 64.21 | filter or cover glass |
| 16 | infinity | 1.1899 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -2.8731 | 8.2291E-04 | -5.3435E-05 | 1.1864E-06 | -1.3089E-08 | 7E-11 |
| 2 | -1.6468 | 1.6216E-03 | -9.343E-05 | 2.7586E-06 | -3.5852E-08 | 3.2E-10 |
| 9 | 0.1015 | 1.1305E-05 | -4.7788E-08 | -9.7165E-09 | 2.1142E-10 | -2.4942E-12 |
| 12 | 40.9213 | 4.5921E-04 | 4.5781E-06 | -2.938E-07 | 2.2168E-08 | -5.8381E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.48 | mm | 0.0955 | printed | TABLE-US-00010 or the text next to it |
| ih | image height of the chief ray, magnitude | 34 deg | 4.77 | mm | 0.0477 | printed | text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals, so the focal length that follows from the table
  (8.566 mm) can differ a little from the printed one.
