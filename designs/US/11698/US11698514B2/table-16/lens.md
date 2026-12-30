# Miniature camera lens, 6 elements, 5.99 mm, f/2.48

- lens: US11698514B2/table-16
- source: US11698514B2
- example: Table 16, TABLE-US-00016 in text.md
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
of 22.4 degrees.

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
| 1 | 1.5245 | 1.0626 | 1.55 / 56.1 | element 1, asphere |
| 2 | -20.4960 | 0.114 | air | asphere |
| 3 | -13.0677 | 0.24 | 1.67 / 19.4 | element 2, asphere |
| 4 | 3.9204 | 0.5986 | air | asphere |
| 5 | -5.4228 | 0.2872 | 1.67 / 20.4 | element 3, asphere |
| 6 | -2.5107 | 0.0595 | air | asphere |
| 7 | -4.0968 | 0.2479 | 1.55 / 56.1 | element 4, asphere |
| 8 | 6.8412 | 0.6935 | air | asphere |
| 9 | -7.7843 | 0.3 | 1.55 / 56.1 | element 5, asphere |
| 10 | -82.8259 | 0.6 | air | asphere |
| 11 | -19.9399 | 0.5411 | 1.64 / 23.5 | element 6, asphere |
| 12 | 22.2627 | 0.0519 | air | asphere |
| 13 | infinity | 0.11 | 1.52 / 64.2 | filter or cover glass |
| 14 | infinity | 0.5337 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.2977 | 1.3055E-02 | -3.2943E-02 | 1.4496E-01 | -3.2166E-01 | 4.3682E-01 | -3.6465E-01 | 1.8254E-01 | -4.9986E-02 | 5.6786E-03 |
| 2 | 19.9588 | -2.0428E-02 | 2.1821E-01 | -6.007E-01 | 1.1218E+00 | -1.4405E+00 | 1.206E+00 | -6.2481E-01 | 1.822E-01 | -2.2895E-02 |
| 3 | -48.3042 | -1.1219E-01 | 4.8105E-01 | -1.2171E+00 | 2.2205E+00 | -2.8851E+00 | 2.538E+00 | -1.4139E+00 | 4.4868E-01 | -6.1624E-02 |
| 4 | -76.1461 | 3.1267E-02 | 7.9267E-02 | -4.4627E-01 | 1.2374E+00 | -2.2387E+00 | 2.5498E+00 | -1.7323E+00 | 6.3509E-01 | -9.6775E-02 |
| 5 | -12.0244 | -8.1451E-02 | -8.43E-02 | 8.8626E-01 | -4.0887E+00 | 7.1463E+00 | -4.2391E+00 | -4.2379E+00 | 7.529E+00 | -3.0982E+00 |
| 6 | -62.1679 | -4.7474E-01 | 2.006E+00 | -4.9675E+00 | 7.196E+00 | -6.5286E+00 | 5.0044E+00 | -5.4772E+00 | 4.7663E+00 | -1.6401E+00 |
| 7 | -45.7201 | -3.5408E-01 | 7.2764E-01 | 1.263E+00 | -1.2855E+01 | 3.8809E+01 | -6.2134E+01 | 5.5947E+01 | -2.6816E+01 | 5.3462E+00 |
| 8 | -11.8646 | -2.5215E-01 | 4.9666E-01 | -7.6719E-01 | 1.0381E+00 | -6.6055E-01 | 1.7848E-02 | 9.8127E-02 | 3.1389E-02 | -2.8465E-02 |
| 9 | 0 | -8.0912E-03 | -6.792E-03 | -2.1736E-02 | 4.9312E-02 | -2.0538E-02 | -6.4199E-03 | 7.223E-03 | -2.0015E-03 | 1.8924E-04 |
| 10 | 0 | 7.2025E-03 | 1.4388E-02 | -7.2278E-02 | 1.0353E-01 | -8.1075E-02 | 3.871E-02 | -1.1304E-02 | 1.8531E-03 | -1.3019E-04 |
| 11 | 60.5913 | -7.2409E-02 | 7.2369E-02 | -5.4504E-02 | 2.905E-02 | -9.8617E-03 | 1.9088E-03 | -1.9194E-04 | 9.5762E-06 | -3.0055E-07 |
| 12 | 0 | -1.1944E-01 | 1.0355E-01 | -8.958E-02 | 5.74E-02 | -2.5398E-02 | 7.5112E-03 | -1.418E-03 | 1.5295E-04 | -7.0451E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.99 | mm | 0.224 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.545 for 1.55 / 56.1,
  1.644 for 1.64 / 23.5, 1.671 for 1.67 / 19.4, 1.667 for 1.67 / 20.4 the focal length is 5.96 mm
  and the rays meet; with the printed ones it is 5.781 mm. These finer indices are those of common
  plastics and glasses with the same Abbe number, our choice.
