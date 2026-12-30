# Miniature camera lens, 6 elements, 5.99 mm, f/2.48

- lens: US11698514B2/table-19
- source: US11698514B2
- example: Table 19, TABLE-US-00019 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.99
- f_number: 2.48
- half_field_deg: 23.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd from the patent "Imaging lens assembly".
It has 6 elements and 12 aspheric surfaces. The focal length is 5.99 mm at f/2.48, with a half field
of 23.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.5412 behind surface 1, as printed in the patent.
- F-number 2.48 (focal length divided by entrance pupil diameter).
- Half field: 23.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.5237 | 1.0589 | 1.55 / 56.1 | element 1, asphere |
| 2 | -28.2231 | 0.1149 | air | asphere |
| 3 | -15.6636 | 0.24 | 1.67 / 19.4 | element 2, asphere |
| 4 | 3.9027 | 0.5986 | air | asphere |
| 5 | -5.3627 | 0.2801 | 1.67 / 20.4 | element 3, asphere |
| 6 | -2.7145 | 0.0595 | air | asphere |
| 7 | -4.8484 | 0.2458 | 1.55 / 56.1 | element 4, asphere |
| 8 | 7.0231 | 0.7309 | air | asphere |
| 9 | -7.3808 | 0.3 | 1.55 / 56.1 | element 5, asphere |
| 10 | 610.4620 | 0.6 | air | asphere |
| 11 | -445.5291 | 0.5334 | 1.64 / 23.5 | element 6, asphere |
| 12 | 12.3551 | 0.043 | air | asphere |
| 13 | infinity | 0.11 | 1.52 / 64.2 | filter or cover glass |
| 14 | infinity | 0.5248 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.2971 | 1.2588E-02 | -2.8891E-02 | 1.2547E-01 | -2.6917E-01 | 3.5358E-01 | -2.8515E-01 | 1.3774E-01 | -3.6309E-02 | 3.9392E-03 |
| 2 | 45.0311 | -1.8988E-02 | 1.9259E-01 | -4.7146E-01 | 7.6497E-01 | -8.4575E-01 | 5.9915E-01 | -2.5759E-01 | 6.1899E-02 | -6.5153E-03 |
| 3 | -49.1425 | -1.0499E-01 | 4.2638E-01 | -9.7235E-01 | 1.5445E+00 | -1.7196E+00 | 1.2908E+00 | -6.1594E-01 | 1.7106E-01 | -2.141E-02 |
| 4 | -75.8084 | 4.1534E-02 | 4.4455E-03 | -5.4133E-02 | -1.243E-01 | 7.2954E-01 | -1.4572E+00 | 1.503E+00 | -7.8901E-01 | 1.6506E-01 |
| 5 | -11.722 | -7.2504E-02 | -1.237E-01 | 1.282E+00 | -7.2468E+00 | 1.9616E+01 | -3.1829E+01 | 3.1195E+01 | -1.7187E+01 | 4.1458E+00 |
| 6 | -64.6233 | -4.0133E-01 | 1.5357E+00 | -2.9873E+00 | 1.3949E-01 | 1.0817E+01 | -2.1373E+01 | 1.8408E+01 | -7.1176E+00 | 8.6947E-01 |
| 7 | -41.768 | -3.2459E-01 | 4.8365E-01 | 2.3487E+00 | -1.7265E+01 | 5.1045E+01 | -8.2161E+01 | 7.4818E+01 | -3.6386E+01 | 7.3789E+00 |
| 8 | -10.8776 | -2.4849E-01 | 4.2053E-01 | -3.7297E-01 | -1.839E-01 | 1.8599E+00 | -3.2729E+00 | 2.6708E+00 | -1.0665E+00 | 1.6838E-01 |
| 9 | 0 | -9.6849E-03 | -5.9005E-03 | -2.2896E-02 | 5.16E-02 | -2.3536E-02 | -4.1042E-03 | 6.1883E-03 | -1.7573E-03 | 1.6584E-04 |
| 10 | 0 | 7.0968E-03 | 1.2535E-02 | -7.1273E-02 | 1.0218E-01 | -7.9456E-02 | 3.7582E-02 | -1.0847E-02 | 1.7525E-03 | -1.2093E-04 |
| 11 | -29.9995 | -7.3752E-02 | 9.2067E-02 | -8.7796E-02 | 5.961E-02 | -2.7529E-02 | 8.4124E-03 | -1.6563E-03 | 1.9136E-04 | -9.7503E-06 |
| 12 | 0 | -1.2544E-01 | 1.2408E-01 | -1.1195E-01 | 7.1521E-02 | -3.0882E-02 | 8.8104E-03 | -1.5935E-03 | 1.6411E-04 | -7.2129E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.99 | mm | 0.221 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.545 for 1.55 / 56.1,
  1.639 for 1.64 / 23.5, 1.671 for 1.67 / 19.4, 1.667 for 1.67 / 20.4 the focal length is 5.961 mm
  and the rays meet; with the printed ones it is 5.785 mm. These finer indices are those of common
  plastics and glasses with the same Abbe number, our choice.
