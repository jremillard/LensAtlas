# Miniature camera lens, 6 elements, 5.99 mm, f/2.18

- lens: US11698514B2/table-22
- source: US11698514B2
- example: Table 22, TABLE-US-00022 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.99
- f_number: 2.18
- half_field_deg: 22.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd from the patent "Imaging lens assembly".
It has 6 elements and 12 aspheric surfaces. The focal length is 5.99 mm at f/2.18, with a half field
of 22.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.7412 behind surface 1, as printed in the patent.
- F-number 2.18 (focal length divided by entrance pupil diameter).
- Half field: 22.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.5566 | 1.1419 | 1.55 / 56.1 | element 1, asphere |
| 2 | -10.8061 | 0.1126 | air | asphere |
| 3 | -8.2940 | 0.24 | 1.67 / 19.4 | element 2, asphere |
| 4 | 4.1116 | 0.5971 | air | asphere |
| 5 | -5.7656 | 0.2872 | 1.67 / 20.4 | element 3, asphere |
| 6 | -2.6559 | 0.0661 | air | asphere |
| 7 | -4.9595 | 0.24 | 1.55 / 56.1 | element 4, asphere |
| 8 | 4.9555 | 0.6241 | air | asphere |
| 9 | -12.0000 | 0.3373 | 1.55 / 56.1 | element 5, asphere |
| 10 | -12.0000 | 0.6065 | air | asphere |
| 11 | -5.2845 | 0.47 | 1.64 / 23.5 | element 6, asphere |
| 12 | -115.5665 | 0.0626 | air | asphere |
| 13 | infinity | 0.11 | 1.52 / 64.2 | filter or cover glass |
| 14 | infinity | 0.5444 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.3076 | 1.2419E-02 | -2.5426E-02 | 8.6914E-02 | -1.5123E-01 | 1.6526E-01 | -1.1389E-01 | 4.837E-02 | -1.1459E-02 | 1.1124E-03 |
| 2 | 24.508 | -2.0629E-02 | 2.0158E-01 | -5.4275E-01 | 1.0022E+00 | -1.2803E+00 | 1.0825E+00 | -5.7447E-01 | 1.7243E-01 | -2.2198E-02 |
| 3 | -38.6712 | -1.0714E-01 | 3.9838E-01 | -8.4214E-01 | 1.2414E+00 | -1.2706E+00 | 8.7336E-01 | -3.8193E-01 | 9.6671E-02 | -1.0846E-02 |
| 4 | -67.9587 | 1.0792E-02 | 1.4699E-01 | -5.4354E-01 | 1.3167E+00 | -2.2049E+00 | 2.4067E+00 | -1.6179E+00 | 6.0583E-01 | -9.7729E-02 |
| 5 | -16.7985 | -1.0582E-01 | 2.529E-01 | -1.9124E+00 | 8.9829E+00 | -2.883E+01 | 5.6874E+01 | -6.738E+01 | 4.3889E+01 | -1.2037E+01 |
| 6 | -68.099 | -5.1319E-01 | 2.7557E+00 | -1.0954E+01 | 3.2149E+01 | -6.6152E+01 | 9.0322E+01 | -7.803E+01 | 3.8622E+01 | -8.3164E+00 |
| 7 | -60.9813 | -4.1294E-01 | 1.7583E+00 | -6.1191E+00 | 1.6771E+01 | -3.1408E+01 | 3.848E+01 | -3.0036E+01 | 1.3642E+01 | -2.7356E+00 |
| 8 | -12.9421 | -2.5876E-01 | 5.8786E-01 | -1.2378E+00 | 2.5672E+00 | -3.751E+00 | 3.7196E+00 | -2.455E+00 | 9.6794E-01 | -1.6916E-01 |
| 9 | 0 | -1.0522E-02 | -2.7876E-03 | -4.0873E-03 | -1.8313E-02 | 7.2069E-02 | -7.3556E-02 | 3.4408E-02 | -7.7817E-03 | 6.9258E-04 |
| 10 | 0 | 1.3108E-02 | -1.1331E-02 | 2.2721E-02 | -4.3029E-02 | 4.4684E-02 | -2.5148E-02 | 7.7913E-03 | -1.2692E-03 | 8.7127E-05 |
| 11 | 1.3041 | -8.1952E-02 | 4.755E-02 | 7.6394E-03 | -2.2892E-02 | 1.2214E-02 | -3.2717E-03 | 4.8221E-04 | -3.6277E-05 | 1.0239E-06 |
| 12 | 0 | -1.3006E-01 | 1.026E-01 | -9.0104E-02 | 6.7683E-02 | -3.5811E-02 | 1.2129E-02 | -2.5007E-03 | 2.8481E-04 | -1.3579E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.99 | mm | 0.246 | printed | TABLE-US-00022 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.545 for 1.55 / 56.1,
  1.644 for 1.64 / 23.5, 1.671 for 1.67 / 19.4, 1.667 for 1.67 / 20.4 the focal length is 5.955 mm
  and the rays meet; with the printed ones it is 5.761 mm. These finer indices are those of common
  plastics and glasses with the same Abbe number, our choice.
