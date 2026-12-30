# Miniature camera lens, 7 elements, 3.956 mm, f/2.05

- lens: US10488622B2/table-1
- source: US10488622B2
- example: Table 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.956
- f_number: 2.05
- half_field_deg: 37.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
7 elements and 14 aspheric surfaces. The focal length is 3.956 mm at f/2.05, with a half field of
37.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number 2.05 (focal length divided by entrance pupil diameter).
- Half field: 37.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.3641 | 0.18 | 1.6713 / 19.24 | element 1, asphere |
| 2 | 4.4299 | 0.102 | air | asphere |
| 3 | 3.3229 | 0.504 | 1.5445 / 55.99 | element 2, asphere |
| 4 | -13.6952 | 0.03 | air | asphere |
| 5 | 2.5043 | 0.247 | 1.6713 / 19.24 | element 3, asphere |
| 6 | 2.6625 | 0.513 | air | asphere |
| 7 | 8.5364 | 0.408 | 1.6713 / 19.24 | element 4, asphere |
| 8 | 4.6998 | 0.265 | air | asphere |
| 9 | -12.7713 | 1.049 | 1.5352 / 56.12 | element 5, asphere |
| 10 | -1.1291 | 0.02 | air | asphere |
| 11 | 16.3576 | 0.522 | 1.7000 / 54.00 | element 6, asphere |
| 12 | 3.2599 | 0.1 | air | asphere |
| 13 | 3.7970 | 0.574 | 1.5352 / 56.12 | element 7, asphere |
| 14 | 1.5245 | 1.154 | air | asphere |
| 15 | infinity | 0.21 | 1.5168 / 64.17 | filter or cover glass |
| 16 | infinity | 0.286 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.086312 | -2.683E-02 | -6.8997E-03 | 6.2264E-03 | 2.9877E-03 | -5.5316E-03 | 2.0288E-03 | 0 |
| 2 | -3.6151 | -1.9586E-02 | -8.1655E-03 | 7.5934E-03 | 4.769E-03 | -6.8178E-03 | 2.9259E-03 | 0 |
| 3 | -6.1246 | -1.6192E-02 | -2.1488E-02 | -2.2485E-02 | -2.2581E-04 | 1.1274E-02 | -1.3321E-02 | 0 |
| 4 | 123.73 | -7.1314E-02 | -1.3491E-02 | -7.2086E-03 | 9.4814E-04 | 3.311E-04 | -4.9111E-03 | 8.5662E-04 |
| 5 | 0 | -5.9882E-03 | 7.9002E-03 | 5.4456E-03 | -4.887E-03 | -2.8227E-04 | 1.6692E-04 | -1.4331E-04 |
| 6 | 0 | 3.1767E-03 | 1.2204E-02 | 1.9804E-03 | -1.3409E-03 | -2.7365E-03 | 9.218E-04 | -6.3108E-04 |
| 7 | -11.968 | -1.1292E-01 | -1.4683E-02 | -1.1327E-02 | 9.1874E-03 | 7.6493E-03 | 1.3209E-03 | -2.3738E-03 |
| 8 | 8.7903 | -7.0619E-02 | -5.8584E-03 | 1.5392E-04 | -9.9094E-04 | 5.7745E-05 | 0 | 0 |
| 9 | 7.1642 | 1.0697E-03 | 1.5933E-02 | -8.7167E-03 | -3.5765E-04 | 3.8531E-04 | 0 | 0 |
| 10 | -2.9427 | -7.3186E-02 | 1.8094E-02 | -1.9554E-03 | 7.1255E-04 | 0 | 0 | 0 |
| 11 | 26.198 | -1.8638E-02 | 1.8851E-03 | 7.4067E-05 | -4.0033E-05 | 0 | 0 | 0 |
| 12 | -2.258 | -3.4888E-03 | -2.1361E-04 | -2.4128E-05 | 1.4691E-07 | 0 | 0 | 0 |
| 13 | -1.7846 | -1.1752E-03 | -2.512E-04 | -6.4306E-06 | 1.953E-06 | 0 | 0 | 0 |
| 14 | -6.663 | -1.0503E-02 | 2.0216E-03 | -2.1041E-04 | 7.368E-06 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.956 | mm | 0.0158 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 37.5 deg | 2.99 | mm | 0.0598 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
