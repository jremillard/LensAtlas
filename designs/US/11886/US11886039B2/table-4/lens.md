# Miniature camera lens, 6 elements, 3.56 mm

- lens: US11886039B2/table-4
- source: US11886039B2
- example: Table 4, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.56
- half_field_deg: 42.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd. from the patent "Optical imaging lens
group". It has 6 elements and 12 aspheric surfaces. The focal length is 3.56 mm, with a half field
of 42.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.3563 behind surface 1, as printed in the patent.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 42.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.2303 | 0.5345 | 1.55 / 56.1 | element 1, asphere |
| 2 | 5.1564 | 0.0396 | air | asphere |
| 3 | 6.4276 | 0.21 | 1.68 / 19.2 | element 2, asphere |
| 4 | 2.4423 | 0.1802 | air | asphere |
| 5 | 16.0176 | 0.2385 | 1.65 / 23.5 | element 3, asphere |
| 6 | 22.0557 | 0.1575 | air | asphere |
| 7 | -28.3158 | 0.3133 | 1.55 / 56.1 | element 4, asphere |
| 8 | -5.8096 | 0.5379 | air | asphere |
| 9 | 11.5543 | 0.3299 | 1.62 / 25.9 | element 5, asphere |
| 10 | -5.2668 | 0.6203 | air | asphere |
| 11 | -1.6814 | 0.2983 | 1.54 / 55.7 | element 6, asphere |
| 12 | 5.1471 | 0.13 | air | asphere |
| 13 | infinity | 0.11 | 1.52 / 64.2 | filter or cover glass |
| 14 | infinity | 0.29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 1.873E-03 | 4.4254E-02 | -1.3456E-01 | 3.8559E-01 | -6.5329E-01 | 6.4785E-01 | -2.6891E-01 | 0 | 0 |
| 2 | 0 | -1.5523E-01 | 6.3307E-01 | -2.2047E+00 | 8.6274E+00 | -2.5692E+01 | 4.6242E+01 | -4.3912E+01 | 1.6616E+01 | 0 |
| 3 | 0 | -1.5547E-01 | 7.1096E-01 | -1.2316E+00 | 9.0981E-01 | 9.1265E-01 | -3.0463E+00 | 3.985E+00 | -2.6682E+00 | 0 |
| 4 | 0 | -1.946E-02 | 5.7422E-01 | -1.9281E+00 | 7.0202E+00 | -1.9711E+01 | 3.6729E+01 | -3.7226E+01 | 1.6226E+01 | 0 |
| 5 | 0 | -2.1955E-01 | 4.3634E-01 | -3.4249E+00 | 1.7695E+01 | -5.9219E+01 | 1.1677E+02 | -1.1864E+02 | 4.0068E+01 | 1.2988E+01 |
| 6 | 0 | -2.3572E-01 | 2.7717E-01 | -1.0393E+00 | 3.0164E+00 | -5.6586E+00 | 6.7556E+00 | -3.7314E+00 | 5.431E-01 | 0 |
| 7 | 5 | -1.8044E-01 | -1.2033E-01 | 1.1802E+00 | -3.8118E+00 | 8.0765E+00 | -9.8408E+00 | 6.6426E+00 | -2.3186E+00 | 3.2582E-01 |
| 8 | -89.8305 | -1.732E-01 | -5.309E-02 | 5.6184E-01 | -1.415E+00 | 2.3968E+00 | -2.355E+00 | 1.2822E+00 | -3.6141E-01 | 4.1179E-02 |
| 9 | -81.8297 | 1.744E-02 | -1.0564E-01 | -2.0867E-01 | 5.403E-01 | -6.6241E-01 | 4.663E-01 | -1.8855E-01 | 4.1777E-02 | -4.02E-03 |
| 10 | 4.0686 | 1.4545E-01 | -1.6335E-01 | -1.4235E-01 | 4.1133E-01 | -4.3766E-01 | 2.6106E-01 | -8.846E-02 | 1.5817E-02 | -1.16E-03 |
| 11 | -1.2068 | 8.2897E-02 | -1.9125E-01 | 1.5809E-01 | -6.686E-02 | 1.7382E-02 | -2.95E-03 | 3.24E-04 | -2.1E-05 | 6.13E-07 |
| 12 | -76.0374 | -3.109E-02 | -2.182E-02 | 1.2666E-02 | -1.32E-03 | -7E-04 | 2.29E-04 | -2.5E-05 | 9.82E-07 | 1.01E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.56 | mm | 0.0577 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.535 for 1.54 / 55.7,
  1.546 for 1.55 / 56.1, 1.615 for 1.62 / 25.9, 1.646 for 1.65 / 23.5, 1.678 for 1.68 / 19.2 the
  focal length is 3.566 mm and the rays meet; with the printed ones it is 3.51 mm. These finer
  indices are those of common plastics and glasses with the same Abbe number, our choice.
