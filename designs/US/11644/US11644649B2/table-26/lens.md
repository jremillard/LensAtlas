# Miniature camera lens, 6 elements, 6 mm

- lens: US11644649B2/table-26
- source: US11644649B2
- example: Table 26, TABLE-US-00026 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6
- half_field_deg: 23.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd from the patent "Optical imaging lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 6 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 23.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.6761 | 0.8677 | 1.55 / 56.1 | element 1, asphere |
| 2 | -62.2844 | 0.03 | air | asphere |
| 3 | 7.2939 | 0.21 | 1.67 / 20.4 | element 2, asphere |
| 4 | 2.3854 | 0.2644 | air | asphere |
| 5 | infinity | 0.1931 | air | stop |
| 6 | -74.1635 | 0.21 | 1.55 / 56.1 | element 3, asphere |
| 7 | -2392.2162 | 0.3152 | air | asphere |
| 8 | -7.0304 | 0.3376 | 1.65 / 23.5 | element 4, asphere |
| 9 | -3.7692 | 0.8962 | air | asphere |
| 10 | -2.4885 | 0.2126 | 1.55 / 56.1 | element 5, asphere |
| 11 | -5.0275 | 0.8866 | air | asphere |
| 12 | -2.7513 | 0.2829 | 1.55 / 56.1 | element 6, asphere |
| 13 | -11.5813 | 0.3017 | air | asphere |
| 14 | infinity | 0.21 | 1.52 / 64.2 | filter or cover glass |
| 15 | infinity | 0.3019 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.0733 | -2.8475E-03 | 3.6954E-03 | -1.2819E-02 | 2.4664E-02 | -2.6291E-02 | 1.2884E-02 | -2.514E-03 |
| 2 | 64.1211 | -3.7993E-02 | 2.0471E-01 | -4.6319E-01 | 5.6761E-01 | -3.782E-01 | 1.2887E-01 | -1.7703E-02 |
| 3 | 9.6846 | -7.5868E-02 | 2.2486E-01 | -4.7154E-01 | 5.9115E-01 | -3.4007E-01 | 6.4343E-02 | 3.9566E-03 |
| 4 | 0.9521 | -3.1391E-02 | 9.1137E-02 | -2.7362E-01 | 8.7801E-01 | -1.3716E+00 | 1.3304E+00 | -5.5413E-01 |
| 6 | -109.8026 | -5.8708E-03 | -1.624E-01 | 3.1278E-01 | 2.0134E-03 | -9.2292E-02 | 1.1933E-01 | -1.0614E-01 |
| 7 | 99 | 5.2723E-03 | -2.0733E-01 | 1.6324E-01 | 7.9041E-01 | -1.7364E+00 | 1.7394E+00 | -7.0886E-01 |
| 8 | -17.7816 | 1.5867E-02 | -1.1623E-01 | -2.3542E-01 | 1.0443E+00 | -1.557E+00 | 1.1576E+00 | -3.4053E-01 |
| 9 | 3.1902 | 2.2774E-02 | -8.7616E-02 | -9.0804E-02 | 3.3087E-01 | -3.8094E-01 | 2.0134E-01 | -3.414E-02 |
| 10 | 3.1223 | 8.5206E-02 | -3.5841E-01 | 3.0782E-01 | -1.8784E-01 | 1.4065E-02 | 6.3937E-02 | -1.9294E-02 |
| 11 | 2.6686 | 1.1879E-01 | -3.2346E-01 | 3.2518E-01 | -2.3047E-01 | 1.1784E-01 | -3.3225E-02 | 3.6623E-03 |
| 12 | -0.3598 | 3.4838E-03 | -1.0903E-02 | 1.4092E-02 | -7.5202E-03 | 2.3858E-03 | -3.922E-04 | 2.5498E-05 |
| 13 | 11.453 | -6.3137E-02 | 1.5928E-02 | -4.0396E-03 | 2.235E-03 | -9.1388E-04 | 1.6644E-04 | -1.0269E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6 | mm | 0.127 | printed | TABLE-US-00026 or the text next to it |
| ih | image height of the chief ray, magnitude | 23.2 deg | 2.62 | mm | 0.0262 | printed | text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.546 for 1.55 / 56.1,
  1.646 for 1.65 / 23.5, 1.667 for 1.67 / 20.4 the focal length is 5.995 mm and the rays meet; with
  the printed ones it is 5.883 mm. These finer indices are those of common plastics and glasses with
  the same Abbe number, our choice.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, none,
  5, 6, 7, 8, 9, 10, 11, 12, 13, 14.
