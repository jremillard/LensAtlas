# Wide-angle lens, 6 elements, 1.19 mm, f/2

- lens: US10042143B2/example-7
- source: US10042143B2
- example: Example 7, TABLE-US-00018 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.19
- f_number: 2
- half_field_deg: 87
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing lens system, image
capturing apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The focal
length is 1.19 mm at f/2, with a half field of 87 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- F-number 2 (focal length divided by entrance pupil diameter).
- Half field: 87 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.999 | 3.231 | 1.515 / 56.5 | element 1, asphere |
| 2 | 53.247 | 3.91 | air | asphere |
| 3 | 3.364 | 2.43 | 1.544 / 55.9 | element 2, asphere |
| 4 | 0.718 | 3.713 | air | asphere |
| 5 | 4.713 | 2.104 | 1.660 / 20.4 | element 3, asphere |
| 6 | -22.275 | 1.127 | air | asphere |
| 7 | infinity | 0.046 | air | stop |
| 8 | 3.885 | 0.93 | 1.523 / 52.3 | element 4, asphere |
| 9 | -1.614 | 0.05 | air | asphere |
| 10 | -1.624 | 0.363 | 1.671 / 19.5 | element 5, asphere |
| 11 | 139.749 | 0.311 | air | asphere |
| 12 | 2.094 | 2.5 | 1.523 / 52.3 | element 6, asphere |
| 13 | -1.888 | 0.4 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 | filter or cover glass |
| 15 | infinity | 0.576 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.54515 | 4.8412E-04 | -8.1773E-06 | 6.522E-08 | -3.0017E-10 | 8.2309E-13 | -1.2541E-15 | 8.2719E-19 |
| 2 | 0 | 1.2994E-03 | 1.7874E-05 | -1.5865E-06 | 5.3084E-08 | -1.0259E-09 | 1.1189E-11 | -5.1882E-14 |
| 3 | -1.151 | -2.7029E-03 | 8.9714E-05 | -6.3135E-06 | 2.0459E-07 | -2.9061E-09 | 1.5658E-11 | 0 |
| 4 | -1.0398 | 3.7709E-02 | -1.2157E-02 | 9.2405E-03 | -2.8604E-03 | 3.4535E-04 | -1.4886E-05 | -1.4897E-07 |
| 5 | -1.649 | 8.0369E-03 | 1.6732E-03 | -1.0335E-03 | 3.3479E-04 | -6.5171E-05 | 5.3631E-06 | 0 |
| 6 | 86.278 | 9.8344E-03 | -2.9711E-03 | 2.7843E-04 | 5.3998E-06 | -1.3898E-05 | 2.6097E-06 | -1.0831E-07 |
| 8 | -8.3229 | 7.5642E-03 | 1.5135E-03 | -1.3602E-01 | 2.7583E-01 | -4.6361E-01 | 2.8752E-01 | 0 |
| 9 | -6.4987 | -1.5072E-01 | -1.3382E-01 | 2.224E-01 | -2.8968E-01 | 2.1327E-01 | -5.6061E-02 | 0 |
| 10 | -9.0174 | -2.2766E-01 | 1.3499E-01 | -1.2538E-01 | 3.5469E-04 | 1.5087E-01 | -6.9058E-02 | 0 |
| 11 | 0 | -9.6965E-02 | 1.4979E-01 | -1.467E-01 | 9.5933E-02 | -3.2914E-02 | 4.7323E-03 | 0 |
| 12 | -11.026 | 1.1316E-02 | -4.7883E-03 | 1.6284E-03 | -6.2467E-04 | 1.2091E-04 | -7.417E-06 | 0 |
| 13 | -0.5711 | 4.883E-02 | -7.5256E-03 | 2.4225E-03 | -6.1081E-04 | 6.2784E-05 | -1.5117E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.19 | mm | 0.00976 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
