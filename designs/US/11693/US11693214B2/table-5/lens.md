# Miniature camera lens, 6 elements, 3.95 mm, f/1.68

- lens: US11693214B2/table-5
- source: US11693214B2
- example: Table 5, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.95
- f_number: 1.68
- half_field_deg: 36.9
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Imaging lens assembly". It has
6 elements and 12 aspheric surfaces. The focal length is 3.95 mm at f/1.68, with a half field of 59
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.4449 behind surface 1, as printed in the patent.
- F-number 1.68 (focal length divided by entrance pupil diameter).
- Half field: 36.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.6598 | 0.7038 | 1.55 / 56.1 | element 1, asphere |
| 2 | 6.7785 | 0.0869 | air | asphere |
| 3 | 2.9932 | 0.39 | 1.92 / 20.9 | element 2, asphere |
| 4 | 1.9755 | 0.3512 | air | asphere |
| 5 | 7.6402 | 0.476 | 1.54 / 55.9 | element 3, asphere |
| 6 | -70.4453 | 0.3561 | air | asphere |
| 7 | -6.5059 | 0.4473 | 1.54 / 55.9 | element 4, asphere |
| 8 | -2.0647 | 0.03 | air | asphere |
| 9 | -39.9288 | 0.3904 | 1.65 / 23.5 | element 5, asphere |
| 10 | -11.3881 | 0.1414 | air | asphere |
| 11 | 2.8972 | 0.349 | 1.54 / 55.9 | element 6, asphere |
| 12 | 1.0339 | 0.5708 | air | asphere |
| 13 | infinity | 0.11 | 1.52 / 64.2 | filter or cover glass |
| 14 | infinity | 0.3371 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -2.4418 | 5.9884E-02 | 1.252E-02 | -7.1245E-02 | 1.4101E-01 | -1.503E-01 | 8.2919E-02 | -1.9445E-02 |
| 2 | -58.2503 | -1.7031E-01 | 3.53E-01 | -4.9955E-01 | 5.3066E-01 | -4.0669E-01 | 1.844E-01 | -3.678E-02 |
| 3 | -22.2498 | -8.2834E-02 | 1.7005E-01 | -1.363E-01 | 5.3446E-02 | -9.8162E-03 | 0 | 0 |
| 4 | -8.8489 | 4.3748E-02 | 4.825E-02 | -1.6099E-02 | 1.0532E-02 | 0 | 0 | 0 |
| 5 | 11.2779 | -8.03E-02 | 2.6901E-02 | -8.0864E-02 | 1.5107E-01 | -1.1364E-01 | 2.353E-02 | 2.0176E-02 |
| 6 | 18 | -6.5578E-02 | 3.9312E-02 | -2.3502E-01 | 3.1615E-01 | -1.8188E-01 | 2.0441E-02 | 1.7567E-02 |
| 7 | 9.1913 | -9.1358E-03 | 2.55E-01 | -5.5098E-01 | 4.814E-01 | -2.0903E-01 | 3.2763E-02 | 1.7135E-03 |
| 8 | -8.4608 | 2.3723E-02 | 1.3952E-01 | -4.4187E-01 | 4.678E-01 | -2.3769E-01 | 5.9287E-02 | -5.8798E-03 |
| 9 | 8.586 | 2.4015E-01 | -3.7778E-01 | 1.6217E-01 | -1.8838E-02 | -4.1738E-03 | 1.3279E-03 | -1.0689E-04 |
| 10 | -69.0021 | 2.2254E-01 | -3.6616E-01 | 2.1163E-01 | -6.7669E-02 | 1.333E-02 | -1.5119E-03 | 7.4009E-05 |
| 11 | -64.2647 | -2.546E-01 | 3.1826E-02 | 6.4993E-02 | -3.4925E-02 | 7.7475E-03 | -8.1718E-04 | 3.3285E-05 |
| 12 | -6.9206 | -1.9219E-01 | 1.0351E-01 | -3.0228E-02 | 4.1863E-03 | -1.2383E-04 | -3.0892E-05 | 2.5932E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.95 | mm | 0.0718 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.535 for 1.54 / 55.9,
  1.546 for 1.55 / 56.1, 1.646 for 1.65 / 23.5, 1.923 for 1.92 / 20.9 the focal length is 3.946 mm
  and the rays meet; with the printed ones it is 3.886 mm. These finer indices are those of common
  plastics and glasses with the same Abbe number, our choice.
