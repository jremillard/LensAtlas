# Miniature camera lens, 6 elements, 3.98 mm, f/1.68

- lens: US10996440B2/table-20
- source: US10996440B2
- example: Table 20, TABLE-US-00020 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.98
- f_number: 1.68
- half_field_deg: 37.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD. from the patent "Camera lens assembly".
It has 6 elements and 12 aspheric surfaces. The focal length is 3.98 mm at f/1.68, with a half field
of 37.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.4187 behind surface 1, as printed in the patent.
- F-number 1.68 (focal length divided by entrance pupil diameter).
- Half field: 37.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.6242 | 0.9309 | 1.50 / 81.6 | element 1, asphere |
| 2 | 9.2159 | 0.1043 | air | asphere |
| 3 | 2.9901 | 0.24 | 1.67 / 20.4 | element 2, asphere |
| 4 | 2.1630 | 0.3326 | air | asphere |
| 5 | 9.0274 | 0.4616 | 1.55 / 56.1 | element 3, asphere |
| 6 | 9.5472 | 0.2949 | air | asphere |
| 7 | -7.5808 | 0.472 | 1.54 / 55.9 | element 4, asphere |
| 8 | -1.9191 | 0.03 | air | asphere |
| 9 | infinity | 0.3831 | 1.65 / 23.5 | element 5, asphere |
| 10 | -46.6777 | 0.1345 | air | asphere |
| 11 | 3.5248 | 0.3538 | 1.54 / 55.9 | element 6, asphere |
| 12 | 1.1317 | 0.5652 | air | asphere |
| 13 | infinity | 0.11 | 1.52 / 64.2 | filter or cover glass |
| 14 | infinity | 0.3371 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -2.7162 | 6.8227E-02 | -1.1518E-02 | -1.1816E-02 | 2.4427E-02 | -2.6633E-02 | 1.2275E-02 | -2.7202E-03 |
| 2 | -69.9 | -1.2625E-01 | 1.8691E-01 | -1.9308E-01 | 7.4506E-02 | 5.8693E-03 | -9.6416E-03 | 5.8356E-04 |
| 3 | -15.6913 | -1.1812E-01 | 2.6001E-01 | -2.3607E-01 | 2.0256E-01 | -2.6072E-01 | 2.4229E-01 | -8.1989E-02 |
| 4 | -15.5077 | 6.5486E-02 | -5.3632E-02 | 3.9159E-01 | -8.5693E-01 | 1.1526E+00 | -9.1779E-01 | 3.5398E-01 |
| 5 | -23.8969 | -1.1739E-01 | -1.2218E-01 | 6.7447E-01 | -1.9742E+00 | 3.2062E+00 | -2.7486E+00 | 9.7461E-01 |
| 6 | -61.0322 | -7.6699E-02 | -9.4702E-03 | -1.284E-01 | 2.0427E-01 | -1.5716E-01 | 5.6057E-02 | -2.1937E-03 |
| 7 | -23.8512 | 1.8498E-02 | 1.7299E-01 | -4.735E-01 | 4.7714E-01 | -2.6756E-01 | 7.4336E-02 | -6.822E-03 |
| 8 | -9.8142 | 5.7537E-03 | 7.3887E-02 | -2.409E-01 | 2.6763E-01 | -1.4389E-01 | 3.775E-02 | -3.9006E-03 |
| 9 | -1.7 | 1.8721E-01 | -3.9636E-01 | 2.5939E-01 | -1.0308E-01 | 2.9887E-02 | -5.4309E-03 | 4.2185E-04 |
| 10 | -69.9 | 1.8361E-01 | -3.8288E-01 | 2.747E-01 | -1.1433E-01 | 2.9185E-02 | -4.1006E-03 | 2.3717E-04 |
| 11 | -69.9 | -2.4432E-01 | 2.803E-02 | 7.3817E-02 | -4.3451E-02 | 1.0863E-02 | -1.3117E-03 | 6.221E-05 |
| 12 | -6.9081 | -1.9598E-01 | 1.1947E-01 | -4.3589E-02 | 9.5162E-03 | -1.2232E-03 | 7.9791E-05 | -1.5884E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.98 | mm | 0.0487 | printed | TABLE-US-00020 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.497 for 1.50 / 81.6, 1.517 for 1.52 / 64.2,
  1.535 for 1.54 / 55.9, 1.546 for 1.55 / 56.1, 1.646 for 1.65 / 23.5, 1.667 for 1.67 / 20.4 the
  focal length is 3.976 mm and the rays meet; with the printed ones it is 3.938 mm. These finer
  indices are those of common plastics and glasses with the same Abbe number, our choice.
