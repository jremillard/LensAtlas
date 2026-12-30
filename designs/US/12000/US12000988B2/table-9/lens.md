# Miniature camera lens, 10 elements, 7.49 mm, f/1.8

- lens: US12000988B2/table-9
- source: US12000988B2
- example: Table 9, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.49
- f_number: 1.8
- half_field_deg: 38
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optics Co., Ltd from the patent "Camera lens group". It
has 10 elements and 20 aspheric surfaces. The focal length is 7.49 mm at f/1.8, with a half field of
38 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.6251 behind surface 1, as printed in the patent.
- F-number 1.8 (focal length divided by entrance pupil diameter).
- Half field: 38 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.2333 | 1 | 1.55 / 56.1 | element 1, asphere |
| 2 | 9.9892 | 0.1352 | air | asphere |
| 3 | 17.5000 | 0.28 | 1.67 / 20.4 | element 2, asphere |
| 4 | 15.5000 | 0.0246 | air | asphere |
| 5 | 25.3396 | 0.36 | 1.67 / 20.4 | element 3, asphere |
| 6 | 7.7107 | 0.0882 | air | asphere |
| 7 | 4.0075 | 0.6799 | 1.55 / 56.1 | element 4, asphere |
| 8 | 11.2310 | 0.303 | air | asphere |
| 9 | 6.8597 | 0.36 | 1.67 / 20.4 | element 5, asphere |
| 10 | 6.0526 | 0.5774 | air | asphere |
| 11 | -6.7344 | 0.3637 | 1.55 / 56.1 | element 6, asphere |
| 12 | -4.9379 | 0.04 | air | asphere |
| 13 | 200.0000 | 0.6579 | 1.68 / 19.2 | element 7, asphere |
| 14 | -31.1338 | 0.518 | air | asphere |
| 15 | -24.7859 | 0.4878 | 1.67 / 20.4 | element 8, asphere |
| 16 | -17.5055 | 0.5842 | air | asphere |
| 17 | -5.0565 | 0.56 | 1.62 / 23.5 | element 9, asphere |
| 18 | -7.5744 | 0.2885 | air | asphere |
| 19 | -4.6754 | 0.55 | 1.55 / 56.1 | element 10, asphere |
| 20 | 19.1239 | 0.2428 | air | asphere |
| 21 | infinity | 0.21 | 1.52 / 64.2 | filter or cover glass |
| 22 | infinity | 0.3888 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.4229 | -8.2518E-04 | -4.1676E-04 | -4.5106E-04 | 4.7895E-04 | -3.3479E-04 | 1.3207E-04 | -3.0005E-05 | 3.695E-06 | -1.8992E-07 |
| 2 | -98.0758 | 6.7369E-03 | -1.8466E-02 | 2.1133E-02 | -1.6377E-02 | 8.4573E-03 | -2.8134E-03 | 5.735E-04 | -6.4663E-05 | 3.0728E-06 |
| 3 | -99 | -8.7808E-03 | -2.132E-02 | 4.4756E-02 | -4.1564E-02 | 2.346E-02 | -8.41E-03 | 1.8521E-03 | -2.2691E-04 | 1.1788E-05 |
| 4 | 56.7953 | 1.5689E-02 | -8.9591E-02 | 1.5312E-01 | -1.4399E-01 | 8.3284E-02 | -3.0225E-02 | 6.7159E-03 | -8.3483E-04 | 4.4347E-05 |
| 5 | 99 | 3.7041E-02 | -8.8529E-02 | 1.2396E-01 | -1.101E-01 | 6.2254E-02 | -2.2041E-02 | 4.7566E-03 | -5.7409E-04 | 2.9666E-05 |
| 6 | -54.9244 | 1.982E-02 | -2.3057E-02 | 6.99E-03 | 4.1021E-03 | -5.0425E-03 | 2.5868E-03 | -7.3403E-04 | 1.0801E-04 | -6.4304E-06 |
| 7 | 0.8033 | -1.0294E-02 | -4.3357E-03 | -3.2133E-03 | 8.9043E-03 | -7.3757E-03 | 3.548E-03 | -9.9559E-04 | 1.5047E-04 | -9.5512E-06 |
| 8 | 32.7802 | -1.7565E-02 | -1.3373E-03 | 1.7139E-03 | -3.8664E-03 | 3.741E-03 | -1.8566E-03 | 5.3636E-04 | -8.1702E-05 | 4.6132E-06 |
| 9 | -15.3174 | -2.7573E-02 | 2.558E-04 | -5.7447E-03 | 8.672E-03 | -6.0647E-03 | 2.9102E-03 | -8.9964E-04 | 1.5561E-04 | -1.1666E-05 |
| 10 | -39.3202 | 3.3228E-03 | -1.1091E-02 | 5.8043E-03 | -2.5552E-03 | 2.3472E-03 | -1.3979E-03 | 4.6767E-04 | -8.3679E-05 | 6.1738E-06 |
| 11 | -1.3604 | 6.8437E-03 | 8.5893E-03 | -2.3969E-03 | -5.8822E-03 | 5.8027E-03 | -2.4509E-03 | 5.3502E-04 | -5.7261E-05 | 2.224E-06 |
| 12 | 0.605 | -8.3949E-03 | 4.2655E-02 | -3.1534E-02 | 9.6467E-03 | 4.0728E-04 | -1.1614E-03 | 3.3855E-04 | -4.2695E-05 | 2.0635E-06 |
| 13 | -99 | -2.022E-02 | 1.8603E-02 | -1.5999E-02 | 6.561E-03 | -1.3395E-03 | 1.1142E-04 | 6.3405E-06 | -1.9787E-06 | 1.1069E-07 |
| 14 | 74.3373 | -1.8552E-03 | -2.0799E-02 | 1.6766E-02 | -9.3482E-03 | 3.3915E-03 | -7.8167E-04 | 1.1076E-04 | -8.7215E-06 | 2.8923E-07 |
| 15 | -99 | 1.1884E-02 | -3.5994E-02 | 1.8969E-02 | -6.5143E-03 | 1.4442E-03 | -1.9707E-04 | 1.5703E-05 | -6.5129E-07 | 1.0332E-08 |
| 16 | 26.216 | 2.4209E-02 | -3.1769E-02 | 1.4976E-02 | -4.167E-03 | 7.3852E-04 | -8.5233E-05 | 6.3033E-06 | -2.7424E-07 | 5.3502E-09 |
| 17 | 0.3388 | 2.204E-02 | -1.9934E-02 | 6.8229E-03 | -9.6553E-04 | -3.642E-05 | 2.8975E-05 | -3.6571E-06 | 2.0009E-07 | -4.1908E-09 |
| 18 | 1.1978 | 2.7463E-02 | -1.639E-02 | 4.8872E-03 | -9.017E-04 | 1.0107E-04 | -6.4525E-06 | 1.98E-07 | -9.9001E-10 | -5.5384E-11 |
| 19 | -2.276 | 2.2316E-02 | -9.4349E-03 | 2.0248E-03 | -2.4907E-04 | 1.9237E-05 | -9.5371E-07 | 2.9474E-08 | -5.159E-10 | 3.8938E-12 |
| 20 | 11.4529 | -3.0644E-03 | -8.9203E-04 | 2.0329E-04 | -1.7361E-05 | 5.1007E-07 | 1.9284E-08 | -1.9015E-09 | 5.3178E-11 | -5.2634E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.49 | mm | 0.159 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.545 for 1.55 / 56.1,
  1.667 for 1.67 / 20.4, 1.678 for 1.68 / 19.2 the focal length is 7.49 mm and the rays meet; with
  the printed ones it is 7.343 mm. These finer indices are those of common plastics and glasses with
  the same Abbe number, our choice.
