# Miniature camera lens, 5 elements, 3.29 mm, f/1.8

- lens: US10642002B2/table-8
- source: US10642002B2
- example: Table 8, TABLE-US-00008 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.29
- f_number: 1.8
- half_field_deg: 40.76
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Acoustic Technologies (Shenzhen) Co., Ltd. from the patent "Camera
optical lens". It has 5 elements and 10 aspheric surfaces. The focal length is 3.29 mm at f/1.8,
with a half field of 40.76 degrees.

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
- Half field: 40.76 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.338 | 0.577 | 1.5441 / 56.12 | element 1, asphere |
| 2 | 6.281 | 0.059 | air | asphere |
| 3 | 19.784 | 0.225 | 1.6614 / 20.41 | element 2, asphere |
| 4 | 5.050 | 0.349 | air | asphere |
| 5 | -8.248 | 0.351 | 1.6614 / 20.41 | element 3, asphere |
| 6 | -14.494 | 0.32 | air | asphere |
| 7 | -12.399 | 0.65 | 1.5441 / 56.12 | element 4, asphere |
| 8 | -1.065 | 0.314 | air | asphere |
| 9 | -2.641 | 0.336 | 1.5352 / 56.12 | element 5, asphere |
| 10 | 1.657 | 0.269 | air | asphere |
| 11 | infinity | 0.21 | 1.5168 / 64.17 | filter or cover glass |
| 12 | infinity | 0.48 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.0051289 | -6.7995E-03 | 8.9402E-02 | -3.3527E-01 | 7.4046E-01 | -9.9388E-01 | 7.4649E-01 | -2.7043E-01 |
| 2 | -63.972 | -1.2443E-02 | -2.6282E-01 | 1.1883E+00 | -2.9082E+00 | 4.1611E+00 | -3.233E+00 | 1.0046E+00 |
| 3 | -51.426 | -7.8224E-02 | 1.3793E-01 | 2.8985E-02 | -1.1405E-01 | 1.2567E-01 | -1.2527E-02 | -6.082E-02 |
| 4 | 31.943 | -1.0516E-01 | 1.0439E+00 | -5.8688E+00 | 2.0973E+01 | -4.2926E+01 | 4.6711E+01 | -2.1065E+01 |
| 5 | 93.02 | -2.3175E-01 | 4.9502E-01 | -3.1248E+00 | 1.1859E+01 | -2.5523E+01 | 2.9243E+01 | -1.3751E+01 |
| 6 | 42.217 | -1.7167E-01 | -2.0204E-02 | 3.1813E-01 | -7.8688E-01 | 1.0478E+00 | -6.3209E-01 | 1.4155E-01 |
| 7 | 21.399 | -8.2979E-02 | 8.2851E-02 | -1.3856E-01 | 1.3224E-01 | -6.0878E-02 | 1.3131E-02 | -1.0889E-03 |
| 8 | -1.1131 | 2.2428E-01 | -2.259E-01 | 1.8541E-01 | -9.263E-02 | 2.7326E-02 | -4.4632E-03 | 3.045E-04 |
| 9 | -20.959 | -8.3187E-02 | 3.3172E-02 | -5.0459E-03 | 7.1469E-04 | -1.4755E-04 | 1.9177E-05 | -9.0794E-07 |
| 10 | -10.288 | -7.774E-02 | 3.6833E-02 | -1.4836E-02 | 3.7949E-03 | -6.0256E-04 | 5.3771E-05 | -1.9198E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.29 | mm | 0.0133 | printed | TABLE-US-00008 or the text next to it |
| ih | image height of the chief ray, magnitude | 40.76 deg | 2.9335 | mm | 0.0587 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
