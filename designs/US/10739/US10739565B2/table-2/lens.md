# Miniature camera lens, 5 elements, 3.833 mm, f/2

- lens: US10739565B2/table-2
- source: US10739565B2
- example: Table 2, TABLE-US-00002 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.833
- f_number: 2
- half_field_deg: 39.615
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Communication Technologies (Changzhou) Co., Ltd. from the patent
"Camera optical lens". It has 5 elements and 10 aspheric surfaces. The focal length is 3.833 mm at
f/2, with a half field of 39.615 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.356 behind surface 1, as printed in the patent.
- F-number 2 (focal length divided by the printed entrance pupil diameter of 1.92 mm).
- Half field: 39.615 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.315 | 0.613 | 1.5441 / 56.12 | element 1, asphere |
| 2 | 5.668 | 0.076 | air | asphere |
| 3 | 22.389 | 0.238 | 1.6614 / 20.41 | element 2, asphere |
| 4 | 5.063 | 0.397 | air | asphere |
| 5 | -8.248 | 0.349 | 1.6614 / 20.41 | element 3, asphere |
| 6 | -18.483 | 0.434 | air | asphere |
| 7 | -7.701 | 0.608 | 1.5441 / 56.12 | element 4, asphere |
| 8 | -1.104 | 0.282 | air | asphere |
| 9 | -2.648 | 0.333 | 1.5352 / 56.12 | element 5, asphere |
| 10 | 1.635 | 0.299 | air | asphere |
| 11 | infinity | 0.21 | 1.5168 / 64.17 | filter or cover glass |
| 12 | infinity | 0.561 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.038375 | -1.0732E-02 | 8.3925E-02 | -3.3941E-01 | 7.3876E-01 | -9.9463E-01 | 7.4666E-01 | -2.6876E-01 |
| 2 | -69.928 | -1.4026E-02 | -2.6542E-01 | 1.1848E+00 | -2.9104E+00 | 4.1601E+00 | -3.2327E+00 | 1.0053E+00 |
| 3 | 95.069 | -7.417E-02 | 1.4183E-01 | 3.3331E-02 | -1.1135E-01 | 1.253E-01 | -1.6824E-02 | -6.9004E-02 |
| 4 | 31.373 | -1.0059E-01 | 1.0522E+00 | -5.8678E+00 | 2.0972E+01 | -4.293E+01 | 4.6708E+01 | -2.1079E+01 |
| 5 | 93.005 | -2.3582E-01 | 4.7237E-01 | -3.1396E+00 | 1.1868E+01 | -2.5469E+01 | 2.9308E+01 | -1.4118E+01 |
| 6 | 60.044 | -1.7639E-01 | -1.2147E-02 | 3.1884E-01 | -7.8937E-01 | 1.0431E+00 | -6.3724E-01 | 1.441E-01 |
| 7 | 6.6145 | -8.2445E-02 | 8.4999E-02 | -1.3747E-01 | 1.3259E-01 | -6.0789E-02 | 1.3138E-02 | -1.0878E-03 |
| 8 | -1.12 | 2.2464E-01 | -2.2611E-01 | 1.8546E-01 | -9.2558E-02 | 2.7349E-02 | -4.4565E-03 | 3.0592E-04 |
| 9 | -15.443 | -8.489E-02 | 3.2502E-02 | -5.0686E-03 | 7.2156E-04 | -1.4686E-04 | 1.9136E-05 | -9.1676E-07 |
| 10 | -13.092 | -8.229E-02 | 3.6583E-02 | -1.4835E-02 | 3.8036E-03 | -6.0118E-04 | 5.3742E-05 | -1.9841E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.833 | mm | 0.0153 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 39.615 deg | 3.261 | mm | 0.0652 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
