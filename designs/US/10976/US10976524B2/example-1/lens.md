# Wide-angle lens, 5 elements, 2.09 mm, f/2.2

- lens: US10976524B2/example-1
- source: US10976524B2
- example: Example 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.09
- f_number: 2.2
- half_field_deg: 62.15
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by NEWMAX TECHNOLOGY CO., LTD. from the patent "Five-piece optical lens system
with a wide field of view". It has 5 elements and 10 aspheric surfaces. The focal length is 2.09 mm
at f/2.2, with a half field of 62.15 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- F-number 2.2 (focal length divided by entrance pupil diameter).
- Half field: 62.15 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air |  |
| 2 | -3.571 | 0.289 | 1.54 / 55.9 | element 1, asphere |
| 3 | 33.515 | 0.652 | air | asphere |
| 4 | infinity | -0.007 | air | stop |
| 5 | 4.183 | 0.869 | 1.54 / 55.9 | element 2, asphere |
| 6 | -1.230 | 0.03 | air | asphere |
| 7 | 3.209 | 0.262 | 1.66 / 20.4 | element 3, asphere |
| 8 | 1.542 | 0.363 | air | asphere |
| 9 | -4.166 | 0.986 | 1.54 / 55.9 | element 4, asphere |
| 10 | -0.877 | 0.099 | air | asphere |
| 11 | 1.984 | 0.474 | 1.66 / 20.4 | element 5, asphere |
| 12 | 0.729 | 0.5 | air | asphere |
| 13 | infinity | 0.21 | 1.52 / 64.2 | filter or cover glass |
| 14 | infinity | 0.381 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -66.98 | 3.2691E-01 | -3.1984E-01 | 3.7305E-01 | -3.4073E-01 | 2.1485E-01 | -7.9942E-02 | 1.2209E-02 |
| 3 | -99.536 | 5.9362E-01 | -6.8637E-03 | -2.6524E+00 | 1.1213E+01 | -2.1791E+01 | 2.1743E+01 | -8.7842E+00 |
| 5 | 11.551 | -1.1537E-02 | -1.9254E-01 | 3.2205E-01 | 9.9905E-01 | -1.1465E+01 | 2.4855E+01 | -1.6141E+01 |
| 6 | -0.87167 | 1.8579E-01 | -1.1648E+00 | 4.0613E+00 | -1.0525E+01 | 1.6987E+01 | -1.5507E+01 | 5.8177E+00 |
| 7 | -2.0205 | -5.3616E-02 | -6.6716E-01 | 2.3951E+00 | -5.1253E+00 | 6.3616E+00 | -4.2605E+00 | 1.1369E+00 |
| 8 | -1.5638 | -2.0622E-01 | 2.2264E-01 | -2.7214E-01 | 2.8447E-01 | -2.1326E-01 | 9.3521E-02 | -1.8213E-02 |
| 9 | 3.8804 | 1.5541E-01 | -2.4171E-01 | 3.8544E-01 | -3.1944E-01 | 1.3276E-01 | -2.2723E-02 | 9.1738E-05 |
| 10 | -2.0116 | 1.1737E-01 | -2.6197E-01 | 2.8842E-01 | -1.976E-01 | 1.0415E-01 | -3.38E-02 | 4.5385E-03 |
| 11 | -26.686 | -3.3118E-02 | -2.3778E-01 | 3.0306E-01 | -1.9695E-01 | 6.8642E-02 | -1.1896E-02 | 8.0549E-04 |
| 12 | -4.3636 | -1.3892E-01 | 6.2658E-02 | -1.6139E-02 | 1.0313E-03 | 4.3493E-04 | -1.0449E-04 | 7.1313E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.09 | mm | 0.049 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.544 for 1.54 / 55.9
  the focal length is 2.095 mm and the rays meet; with the printed ones it is 2.132 mm. These finer
  indices are those of common plastics and glasses with the same Abbe number, our choice.
