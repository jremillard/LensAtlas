# Miniature camera lens, 6 elements, 4.122 mm, f/2.2

- lens: US10473893B2/table-1
- source: US10473893B2
- example: Table 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.122
- f_number: 2.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 4.122 mm at f/2.2.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.2 behind surface 1, as printed in the patent.
- F-number 2.2 (focal length divided by entrance pupil diameter).
- Field: image heights up to 3.928.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.895 | 0.431 | 1.5439 / 55.95 | element 1, asphere |
| 2 | 5.847 | 0.085 | air | asphere |
| 3 | 6.443 | 0.376 | 1.6448 / 22.44 | element 2, asphere |
| 4 | 3.193 | 0.336 | air | asphere |
| 5 | 13.274 | 0.595 | 1.7130 / 53.87 | element 3, asphere |
| 6 | -5.097 | 0.357 | air | asphere |
| 7 | -4.437 | 0.337 | 1.7174 / 29.52 | element 4, asphere |
| 8 | -18.217 | 0.282 | air | asphere |
| 9 | 2.796 | 0.55 | 1.5352 / 56.12 | element 5, asphere |
| 10 | -16.895 | 0.866 | air | asphere |
| 11 | -1.331 | 0.2 | 1.5352 / 56.12 | element 6, asphere |
| 12 | -13.776 | 0.35 | air | asphere |
| 13 | infinity | 0.21 | 1.5168 / 64.17 | filter or cover glass |
| 14 | infinity | 0.14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.58637 | 6.8793E-04 | -1.6664E-02 | -2.2535E-02 | 6.4041E-03 | 1.5707E-03 | 1.1784E-02 | -1.7671E-02 |
| 2 | -7.5173 | -1.4764E-01 | 9.2814E-02 | -2.2447E-02 | -1.9355E-02 | 1.7625E-02 | 3.4639E-03 | -1.8548E-02 |
| 3 | 17.161 | -1.6598E-01 | 1.7993E-01 | -5.0835E-02 | -1.139E-02 | 1.599E-02 | 5.7972E-03 | -1.6882E-02 |
| 4 | 5.0033 | -5.1541E-02 | 7.999E-02 | -2.7531E-02 | 1.6112E-02 | -3.15E-02 | 4.371E-02 | -2.536E-02 |
| 5 | 0 | -5.1847E-02 | -1.1555E-03 | -1.6871E-02 | -1.8905E-02 | 2.9028E-02 | -2.308E-02 | 1.167E-02 |
| 6 | -10.227 | -6.2873E-02 | -2.415E-02 | 2.399E-03 | 3.668E-03 | -1.3306E-02 | 8.8513E-03 | -1.8491E-03 |
| 7 | -46.286 | -1.2409E-01 | 7.169E-02 | -1.3664E-02 | -5.7888E-05 | 2.5171E-03 | -1.2757E-03 | 1.5636E-04 |
| 8 | -33.481 | -1.2141E-01 | 6.0532E-02 | -9.1489E-04 | -2.0936E-03 | -3.2043E-04 | 1.1157E-04 | -1.3215E-06 |
| 9 | -4.6341 | -6.4138E-02 | 3.0843E-03 | -7.9059E-04 | -1.1528E-03 | 5.6795E-04 | -1.8832E-04 | 2.321E-05 |
| 10 | 0 | 4.0575E-02 | -3.2166E-02 | 8.9778E-03 | -1.5514E-03 | 1.784E-04 | -1.5711E-05 | 9.0275E-07 |
| 11 | -1.6367 | 2.2815E-02 | -1.5538E-02 | 5.838E-03 | -9.8754E-04 | 8.9884E-05 | -4.2387E-06 | 7.0028E-08 |
| 12 | -151.13 | 6.1013E-03 | -8.2492E-03 | 2.6598E-03 | -5.1099E-04 | 5.2729E-05 | -2.6663E-06 | 5.7411E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.122 | mm | 0.0165 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, 5, 6,
  7, 8, 9, 10, 11, 12, 15, 16.
