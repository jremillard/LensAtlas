# Miniature camera lens, 6 elements, 3.27 mm, f/2.5

- lens: US8643957B2/example-2
- source: US8643957B2
- example: Example 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.27
- f_number: 2.5
- half_field_deg: 37.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical image system". It has
6 elements and 12 aspheric surfaces. The focal length is 3.27 mm at f/2.5, with a half field of 37.8
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number 2.5 (focal length divided by entrance pupil diameter).
- Half field: 37.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.055 | air | stop |
| 2 | 2.839 | 0.384 | 1.544 / 55.9 | element 1, asphere |
| 3 | -34.904 | 0.1 | air | asphere |
| 4 | 5.049 | 0.251 | 1.640 / 23.3 | element 2, asphere |
| 5 | 2.895 | 0.154 | air | asphere |
| 6 | 6.193 | 0.585 | 1.544 / 55.9 | element 3, asphere |
| 7 | -4.975 | 0.405 | air | asphere |
| 8 | -0.978 | 0.261 | 1.640 / 23.3 | element 4, asphere |
| 9 | -1.805 | 0.05 | air | asphere |
| 10 | 5.501 | 0.761 | 1.544 / 55.9 | element 5, asphere |
| 11 | -0.921 | 0.088 | air | asphere |
| 12 | 3.447 | 0.43 | 1.544 / 55.9 | element 6, asphere |
| 13 | 0.689 | 0.7 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 | filter or cover glass |
| 15 | infinity | 0.385 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -4.6131 | -5.1346E-03 | 2.1835E-01 | -8.9151E-01 | 7.6028E-01 | 2.0819E+00 | -3.6132E+00 |
| 3 | 1 | -4.114E-02 | 1.4079E-02 | 2.0928E-01 | -1.1346E+00 | 6.8377E-01 | -2.4595E-01 |
| 4 | -1.4529 | -2.2182E-01 | 5.2109E-01 | -1.2685E+00 | 1.2051E+00 | 2.0388E-02 | -1.8529E+00 |
| 5 | -1.1402 | -2.9462E-01 | 2.9669E-01 | -2.6672E-01 | 8.6264E-02 | -2.706E-01 | 1.2493E-01 |
| 6 | 0.91498 | -1.9115E-01 | -3.8366E-02 | 9.7293E-02 | -9.88E-02 | -1.0843E-01 | 1.2559E-01 |
| 7 | 1 | -5.7057E-02 | -1.5618E-01 | 4.1068E-02 | -1.6683E-02 | -4.2395E-03 | 1.4445E-02 |
| 8 | -1.5933 | 3.5216E-01 | -8.9238E-01 | 1.1122E+00 | -9.443E-01 | 5.9484E-01 | -1.7905E-01 |
| 9 | -2.8576 | 1.1951E-01 | -2.8261E-01 | 3.2869E-01 | -2.4349E-01 | 1.33E-01 | -3.271E-02 |
| 10 | -2.4883 | -1.6304E-01 | 1.7002E-01 | -9.5172E-02 | 1.5033E-02 | 1.1006E-03 | -2.4562E-04 |
| 11 | -5.3171 | -4.9893E-02 | -8.7973E-03 | 1.041E-01 | -8.5626E-02 | 2.6126E-02 | -2.6663E-03 |
| 12 | -20 | -1.2101E-01 | 3.6759E-02 | -6.7267E-03 | 5.1874E-04 | 1.436E-04 | -2.4339E-05 |
| 13 | -4.4562 | -7.7847E-02 | 2.6008E-02 | -6.8669E-03 | 1.1516E-03 | -1.1549E-04 | 5.0679E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.27 | mm | 0.0131 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Table 4 prints 3.6759E-42 for A6 of surface 12, a misprint. With 3.6759E-02, the size of the other
  embodiments, rays meet within 1 micrometer over the field instead of 110.
