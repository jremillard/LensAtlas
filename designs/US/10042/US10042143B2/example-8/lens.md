# Wide-angle lens, 6 elements, 1.29 mm, f/1.95

- lens: US10042143B2/example-8
- source: US10042143B2
- example: Example 8, TABLE-US-00021 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.29
- f_number: 1.95
- half_field_deg: 77.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing lens system, image
capturing apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The focal
length is 1.29 mm at f/1.95, with a half field of 77.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- F-number 1.95 (focal length divided by entrance pupil diameter).
- Half field: 77.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.571 | 4 | 1.515 / 56.5 | element 1, asphere |
| 2 | 39.604 | 3.023 | air | asphere |
| 3 | 3.533 | 2.5 | 1.544 / 56.0 | element 2, asphere |
| 4 | 0.762 | 3.739 | air | asphere |
| 5 | 4.786 | 2.292 | 1.639 / 23.5 | element 3, asphere |
| 6 | -19.583 | 1.164 | air | asphere |
| 7 | infinity | 0.006 | air | stop |
| 8 | 3.755 | 0.996 | 1.534 / 55.9 | element 4, asphere |
| 9 | -1.479 | 0.081 | air | asphere |
| 10 | -1.486 | 0.438 | 1.650 / 21.5 | element 5, asphere |
| 11 | infinity | 0.401 | air | asphere |
| 12 | 2.230 | 2.357 | 1.515 / 56.5 | element 6, asphere |
| 13 | -2.245 | 0.4 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 | filter or cover glass |
| 15 | infinity | 0.554 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1.731 | 2.9285E-04 | -4.6413E-06 | 4.1476E-08 | -2.656E-10 | 1.1923E-12 | -3.1823E-15 | 3.7403E-18 |
| 2 | 0 | 1.6807E-03 | -2.0018E-05 | 6.662E-07 | -3.5077E-08 | 9.7208E-10 | -1.1509E-11 | 4.6881E-14 |
| 3 | -1.1758 | -2.6497E-03 | 7.5749E-05 | -4.8558E-06 | 1.3938E-07 | -1.514E-09 | 4.3365E-12 | 0 |
| 4 | -1.0614 | 3.4409E-02 | -8.7411E-03 | 7.435E-03 | -2.2383E-03 | 2.4917E-04 | -9.5094E-06 | 1.3863E-06 |
| 5 | -1.7378 | 8.6953E-03 | 4.7306E-04 | 3.2502E-04 | -3.4025E-04 | 1.1851E-04 | -2.132E-06 | 0 |
| 6 | 89.669 | 1.0501E-02 | -1.9005E-03 | 7.1382E-04 | -1.3376E-03 | 6.4675E-04 | -1.3316E-04 | 1.075E-05 |
| 8 | -9.9047 | 8.3382E-03 | -2.6028E-02 | -6.261E-02 | 5.5608E-02 | -7.775E-02 | -9.252E-02 | 0 |
| 9 | -4.0309 | -1.646E-01 | 1.069E-01 | -3.8089E-01 | 4.4356E-01 | -2.1308E-01 | 1.3745E-02 | 0 |
| 10 | -5.8298 | -2.3808E-01 | 3.3198E-01 | -6.8382E-01 | 8.2596E-01 | -4.6851E-01 | 1.1052E-01 | 0 |
| 11 | 0 | -8.5351E-02 | 1.3759E-01 | -1.3571E-01 | 9.4179E-02 | -3.4543E-02 | 5.4304E-03 | 0 |
| 12 | -10.065 | 1.0547E-02 | -4.2868E-03 | 1.7229E-03 | -6.123E-04 | 1.1848E-04 | -8.8439E-06 | 0 |
| 13 | -0.4503 | 4.4005E-02 | -8.1635E-03 | 2.5424E-03 | -6.9416E-04 | 6.2075E-05 | -2.1604E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.29 | mm | 0.00659 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
