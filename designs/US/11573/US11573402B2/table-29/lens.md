# Miniature camera lens, 6 elements, 4.64 mm, f/1.82

- lens: US11573402B2/table-29
- source: US11573402B2
- example: Table 29, TABLE-US-00029 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.64
- f_number: 1.82
- half_field_deg: 41.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd. from the patent "Optical imaging lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 4.64 mm at f/1.82, with a
half field of 41.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.5176 behind surface 1, as printed in the patent.
- F-number 1.82 (focal length divided by entrance pupil diameter).
- Half field: 41.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.7506 | 0.7481 | 1.55 / 56.1 | element 1, asphere |
| 2 | 7.1284 | 0.0948 | air | asphere |
| 3 | 13.5379 | 0.23 | 1.67 / 20.4 | element 2, asphere |
| 4 | 4.2622 | 0.3215 | air | asphere |
| 5 | 14.7423 | 0.5999 | 1.55 / 56.1 | element 3, asphere |
| 6 | -800.0000 | 0.1324 | air | asphere |
| 7 | 16.5917 | 0.2747 | 1.67 / 20.4 | element 4, asphere |
| 8 | 19.4467 | 0.3734 | air | asphere |
| 9 | -78.6069 | 0.6226 | 1.55 / 56.1 | element 5, asphere |
| 10 | -2.3813 | 0.5289 | air | asphere |
| 11 | -5.5230 | 0.5142 | 1.55 / 56.1 | element 6, asphere |
| 12 | 2.0826 | 0.619 | air | asphere |
| 13 | infinity | 0.11 | 1.52 / 64.2 | filter or cover glass |
| 14 | infinity | 0.2733 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -6.5426 | 1.4433E-01 | -6.0432E-02 | -7.797E-03 | 6.0485E-02 | -2.5029E-02 | -4.5968E-02 | 5.7711E-02 | -2.5194E-02 | 3.8855E-03 |
| 2 | 3.6771 | -7.4567E-02 | 1.0592E-01 | -2.2616E-01 | 5.557E-01 | -9.2211E-01 | 9.1527E-01 | -5.2529E-01 | 1.6046E-01 | -2.0206E-02 |
| 3 | 75.1249 | -1.3482E-01 | 2.5822E-01 | -4.4907E-01 | 9.9702E-01 | -1.7143E+00 | 1.8543E+00 | -1.1774E+00 | 4.016E-01 | -5.681E-02 |
| 4 | 2.0585 | -7.6265E-02 | 1.3491E-01 | 2.0205E-01 | -1.3522E+00 | 3.4963E+00 | -5.2162E+00 | 4.6042E+00 | -2.2168E+00 | 4.4962E-01 |
| 5 | 98.181 | -9.263E-02 | 2.2316E-01 | -1.1547E+00 | 3.4716E+00 | -6.4494E+00 | 7.3705E+00 | -5.0234E+00 | 1.8601E+00 | -2.8453E-01 |
| 6 | 0 | -1.4574E-01 | 3.237E-02 | 2.7916E-01 | -1.0887E+00 | 1.9316E+00 | -2.0071E+00 | 1.2455E+00 | -4.249E-01 | 6.0871E-02 |
| 7 | 0 | -2.2358E-01 | 9.1186E-02 | 1.3439E-01 | -5.1628E-01 | 8.1612E-01 | -7.9324E-01 | 4.8198E-01 | -1.6352E-01 | 2.3117E-02 |
| 8 | 38.2781 | -1.6488E-01 | 5.8948E-02 | 3.1311E-03 | -2.7318E-02 | 1.8226E-02 | -8.4527E-03 | 5.3168E-03 | -2.149E-03 | 3.2275E-04 |
| 9 | 0 | -2.2049E-02 | -5.4481E-02 | 6.3832E-02 | -8.2162E-02 | 7.737E-02 | -4.6569E-02 | 1.6395E-02 | -3.0044E-03 | 2.1976E-04 |
| 10 | -1.5468 | 2.8315E-02 | -2.4422E-02 | 9.3352E-03 | -7.8624E-03 | 7.29E-03 | -3.0905E-03 | 6.4658E-04 | -6.6592E-05 | 2.7056E-06 |
| 11 | -0.9025 | -1.9544E-01 | 1.4002E-01 | -8.7634E-02 | 4.0521E-02 | -1.1584E-02 | 2.0074E-03 | -2.0703E-04 | 1.1733E-05 | -2.8194E-07 |
| 12 | -15.4867 | -7.3426E-02 | 3.0994E-02 | -1.0016E-02 | 2.0899E-03 | -2.5688E-04 | 1.4465E-05 | 2.1863E-07 | -6.5195E-08 | 2.1679E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.64 | mm | 0.0455 | printed | TABLE-US-00029 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.546 for 1.55 / 56.1,
  1.667 for 1.67 / 20.4 the focal length is 4.663 mm and the rays meet; with the printed ones it is
  4.601 mm. These finer indices are those of common plastics and glasses with the same Abbe number,
  our choice.
