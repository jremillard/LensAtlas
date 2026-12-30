# Miniature camera lens, 5 elements, 3.29 mm, f/1.8

- lens: US10642002B2/table-2
- source: US10642002B2
- example: Table 2, TABLE-US-00002 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.29
- f_number: 1.8
- half_field_deg: 40.715
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Acoustic Technologies (Shenzhen) Co., Ltd. from the patent "Camera
optical lens". It has 5 elements and 10 aspheric surfaces. The focal length is 3.29 mm at f/1.8,
with a half field of 40.715 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.326 behind surface 1, as printed in the patent.
- F-number 1.8 (focal length divided by the printed entrance pupil diameter of 1.83 mm).
- Half field: 40.715 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.339 | 0.58 | 1.5441 / 56.12 | element 1, asphere |
| 2 | 6.266 | 0.059 | air | asphere |
| 3 | 19.767 | 0.222 | 1.6614 / 20.41 | element 2, asphere |
| 4 | 5.063 | 0.351 | air | asphere |
| 5 | -8.248 | 0.35 | 1.6614 / 20.41 | element 3, asphere |
| 6 | -14.054 | 0.322 | air | asphere |
| 7 | -12.167 | 0.648 | 1.5441 / 56.12 | element 4, asphere |
| 8 | -1.066 | 0.311 | air | asphere |
| 9 | -2.642 | 0.337 | 1.5352 / 56.12 | element 5, asphere |
| 10 | 1.658 | 0.27 | air | asphere |
| 11 | infinity | 0.21 | 1.5168 / 64.17 | filter or cover glass |
| 12 | infinity | 0.48 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.0051584 | -6.3785E-03 | 8.9159E-02 | -3.3563E-01 | 7.4014E-01 | -9.9405E-01 | 7.4655E-01 | -2.7003E-01 |
| 2 | -62.89 | -1.2572E-02 | -2.6327E-01 | 1.1878E+00 | -2.9084E+00 | 4.1611E+00 | -3.2328E+00 | 1.0045E+00 |
| 3 | -40.678 | -7.8008E-02 | 1.3857E-01 | 2.9985E-02 | -1.1366E-01 | 1.2544E-01 | -1.3348E-02 | -6.1665E-02 |
| 4 | 31.747 | -1.0329E-01 | 1.0449E+00 | -5.8687E+00 | 2.0974E+01 | -4.2924E+01 | 4.6715E+01 | -2.1065E+01 |
| 5 | 93.015 | -2.3128E-01 | 4.937E-01 | -3.125E+00 | 1.1862E+01 | -2.552E+01 | 2.9241E+01 | -1.3764E+01 |
| 6 | 40.018 | -1.7164E-01 | -1.9119E-02 | 3.1825E-01 | -7.8736E-01 | 1.0475E+00 | -6.3211E-01 | 1.4174E-01 |
| 7 | 18.902 | -8.2818E-02 | 8.3208E-02 | -1.3832E-01 | 1.3231E-01 | -6.0863E-02 | 1.3133E-02 | -1.0842E-03 |
| 8 | -1.1136 | 2.2431E-01 | -2.259E-01 | 1.8544E-01 | -9.2606E-02 | 2.7336E-02 | -4.461E-03 | 3.0468E-04 |
| 9 | -20.802 | -8.3322E-02 | 3.3136E-02 | -5.0426E-03 | 7.1598E-04 | -1.4744E-04 | 1.917E-05 | -9.1324E-07 |
| 10 | -10.345 | -7.7781E-02 | 3.6825E-02 | -1.4838E-02 | 3.7949E-03 | -6.0253E-04 | 5.3778E-05 | -1.9219E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.29 | mm | 0.0192 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 40.715 deg | 2.9335 | mm | 0.0587 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
