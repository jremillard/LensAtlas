# Miniature camera lens, 6 elements, 3.624 mm, f/2.194

- lens: US10802252B2/table-1
- source: US10802252B2
- example: Table 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.624
- f_number: 2.194
- half_field_deg: 39.625
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.624 mm at f/2.194, with a half field
of 39.625 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.08 behind surface 1, as printed in the patent.
- F-number 2.194 (focal length divided by entrance pupil diameter).
- Half field: 39.625 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.3883 | 0.48 | 1.5441 / 56.04 | element 1, asphere |
| 2 | -7.5166 | 0.03 | air | asphere |
| 3 | -5.6697 | 0.23 | 1.5441 / 56.04 | element 2, asphere |
| 4 | 9.7457 | 0.086 | air | asphere |
| 5 | 46.6580 | 0.2 | 1.9591 / 17.47 | element 3, asphere |
| 6 | 9.4801 | 0.342 | air | asphere |
| 7 | 8.9373 | 0.243 | 1.6713 / 19.24 | element 4, asphere |
| 8 | 6.4528 | 0.331 | air | asphere |
| 9 | 20.6231 | 0.712 | 1.5441 / 56.04 | element 5, asphere |
| 10 | -1.1495 | 0.325 | air | asphere |
| 11 | -0.8366 | 0.216 | 1.5352 / 56.09 | element 6, asphere |
| 12 | 5.4227 | 0.121 | air | asphere |
| 13 | infinity | 0.21 | 1.5168 / 64.17 | filter or cover glass |
| 14 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.16647 | -2.0524E-02 | -2.6453E-02 | -4.9003E-02 | -2.7366E-02 | -5.3292E-02 | -3.4305E-02 | 9.1869E-02 |
| 2 | -108.11 | -9.1353E-03 | 9.03E-03 | -6.9621E-03 | -4.2802E-02 | -5.2572E-02 | 3.8741E-02 | 1.171E-01 |
| 3 | -102.69 | 3.8892E-02 | 5.1407E-02 | -4.0114E-03 | -3.3905E-02 | -1.3E-02 | 1.6774E-02 | -1.4199E-02 |
| 4 | -24.544 | -4.1979E-02 | -9.4354E-02 | -2.0831E-02 | -3.0985E-02 | -6.5138E-03 | 1.0772E-02 | 1.712E-04 |
| 5 | -97.74 | -1.2821E-02 | 5.7287E-02 | -8.6485E-03 | 4.4595E-02 | 5.1374E-02 | -4.3445E-03 | -3.2418E-02 |
| 6 | 71.613 | 5.3333E-02 | 8.7871E-02 | 7.2954E-02 | 2.5404E-03 | 3.4245E-03 | 4.6739E-02 | 1.8034E-01 |
| 7 | 35.677 | -2.1063E-01 | 9.5853E-02 | -1.1105E-01 | -4.3198E-02 | 1.0396E-01 | 1.208E-01 | -2.1055E-01 |
| 8 | 25.88 | -2.1014E-01 | 3.8288E-02 | -8.6168E-03 | -1.2185E-02 | 9.8259E-03 | 3.1443E-02 | -2.0667E-02 |
| 9 | 99.251 | -3.4745E-02 | -6.0523E-02 | 1.567E-02 | -9.5638E-03 | -9.569E-04 | 5.4176E-03 | -1.3496E-03 |
| 10 | -5.3339 | -1.1189E-02 | 2.0584E-02 | -1.651E-02 | 3.1705E-03 | 6.6411E-04 | -5.269E-04 | 8.2797E-05 |
| 11 | -4.2273 | -5.5389E-02 | 1.2238E-02 | 6.1486E-04 | -1.3838E-05 | 1.1453E-06 | -8.1453E-07 | -1.8359E-06 |
| 12 | -104.29 | -3.0277E-02 | 3.9167E-03 | -1.7968E-03 | -1.2672E-05 | -2.5212E-05 | 2.0942E-05 | -1.943E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.624 | mm | 0.0145 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 39.625 deg | 2.994 | mm | 0.0599 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, 5, 6,
  7, 8, 9, 10, 11, 12, 15, 16.
