# Miniature camera lens, 6 elements, 5.37 mm, f/1.88

- lens: US11668908B2/table-11
- source: US11668908B2
- example: Table 11, TABLE-US-00011 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.37
- f_number: 1.88
- half_field_deg: 39.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd from the patent "Optical imaging system".
It has 6 elements and 12 aspheric surfaces. The focal length is 5.37 mm at f/1.88, with a half field
of 39.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.5735 behind surface 1, as printed in the patent.
- F-number 1.88 (focal length divided by entrance pupil diameter).
- Half field: 39.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.0647 | 0.8786 | 1.55 / 56.1 | element 1, asphere |
| 2 | 12.1753 | 0.0449 | air | asphere |
| 3 | 8.8632 | 0.4153 | 1.68 / 19.2 | element 2, asphere |
| 4 | 3.9868 | 0.4862 | air | asphere |
| 5 | -15.4027 | 0.3847 | 1.55 / 56.1 | element 3, asphere |
| 6 | -28.2691 | 0.142 | air | asphere |
| 7 | 11.6651 | 0.33 | 1.67 / 20.4 | element 4, asphere |
| 8 | 14.2972 | 0.5993 | air | asphere |
| 9 | 50.1499 | 0.706 | 1.55 / 56.1 | element 5, asphere |
| 10 | -3.3190 | 0.9453 | air | asphere |
| 11 | -5.1327 | 0.4929 | 1.54 / 55.9 | element 6, asphere |
| 12 | 3.0824 | 0.4788 | air | asphere |
| 13 | infinity | 0.21 | 1.52 / 64.2 | filter or cover glass |
| 14 | infinity | 0.1464 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -2.4857 | 3.6186E-02 | 1.134E-03 | -5.21E-03 | 9.338E-03 | -8.9E-03 | 5.348E-03 | -2.03E-03 | 4.5E-04 | -4.8E-05 |
| 2 | 7.6622 | -4.012E-02 | 5.4867E-02 | -4.244E-02 | 8.442E-03 | 2.4822E-02 | -3.254E-02 | 1.8913E-02 | -5.5E-03 | 6.4E-04 |
| 3 | -13.3184 | -4.08E-02 | 5.7078E-02 | -4.008E-02 | 7.114E-03 | 2.5595E-02 | -3.319E-02 | 1.9736E-02 | -5.91E-03 | 7.15E-04 |
| 4 | -6.3394 | 4.678E-03 | 2.1839E-02 | -1.99E-02 | 5.729E-03 | 5.1019E-02 | -1.1304E-01 | 1.1403E-01 | -5.739E-02 | 1.1849E-02 |
| 5 | -99 | -4.678E-02 | -2.008E-02 | 8.9096E-02 | -3.091E-01 | 5.9567E-01 | -7.0354E-01 | 5.0003E-01 | -1.964E-01 | 3.3042E-02 |
| 6 | 11.4009 | -1.0944E-01 | 6.9001E-02 | -5.392E-02 | 1.5875E-02 | 1.4987E-02 | -3.431E-02 | 2.876E-02 | -1.11E-02 | 1.67E-03 |
| 7 | -94.6814 | -1.3777E-01 | 6.8645E-02 | -2.033E-02 | 9.678E-03 | -2.262E-02 | 1.711E-02 | -5.71E-03 | 1.14E-03 | -1.5E-04 |
| 8 | -81.2533 | -9.084E-02 | 2.0487E-02 | 1.718E-02 | -2.052E-02 | 8.516E-03 | -2.08E-03 | 4.88E-04 | -8.1E-05 | 4.28E-06 |
| 9 | 50 | -1.607E-02 | -2.401E-02 | 1.9272E-02 | -1.485E-02 | 9.339E-03 | -3.9E-03 | 9.54E-04 | -1.2E-04 | 6.24E-06 |
| 10 | -4.5534 | 1.048E-03 | -1.63E-02 | 6.771E-03 | -2.17E-03 | 8.58E-04 | -2.4E-04 | 3.51E-05 | -2.6E-06 | 7.63E-08 |
| 11 | -0.0324 | -6.564E-02 | 1.4735E-02 | 6.51E-04 | -6.2E-04 | 1E-04 | -8.1E-06 | 3.53E-07 | -7.6E-09 | 5.33E-11 |
| 12 | -12.0881 | -3.981E-02 | 1.0354E-02 | -2.02E-03 | 3.19E-04 | -4.1E-05 | 3.86E-06 | -2.4E-07 | 8.26E-09 | -1.2E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.37 | mm | 0.084 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.535 for 1.54 / 55.9,
  1.546 for 1.55 / 56.1, 1.667 for 1.67 / 20.4, 1.678 for 1.68 / 19.2 the focal length is 5.369 mm
  and the rays meet; with the printed ones it is 5.295 mm. These finer indices are those of common
  plastics and glasses with the same Abbe number, our choice.
- The patent does not print the F-number and the field directly. They follow from two conditions of
  its Table 19: TTL f / (ImgH EPD) = 2.58 and f tan(half field) = 4.46 mm. The image height is 4.57
  mm.
