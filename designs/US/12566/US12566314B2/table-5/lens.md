# Miniature camera lens, 5 elements, 4.221 mm, f/2.05

- lens: US12566314B2/table-5
- source: US12566314B2
- example: Table 5, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.221
- f_number: 2.05
- half_field_deg: 34.835
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics (Suzhou) Co., Ltd. from the patent "Camera optical lens". It
has 5 elements and 6 aspheric surfaces. The focal length is 4.221 mm at f/2.05, with a half field of
34.835 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 1.674 behind surface 1, as printed in the patent.
- F-number 2.05 (focal length divided by entrance pupil diameter).
- Half field: 34.835 degrees.
- Image: surface 15, plane.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.763 | 1.048 | 2.1984 / 20.64 | element 1 |
| 2 | 15.390 | 0.618 | air |  |
| 3 | 5.673 | 0.299 | 1.6613 / 20.37 | element 2, asphere |
| 4 | 10.772 | 1.005 | air | asphere |
| 5 | -1.795 | 0.26 | 1.6613 / 20.37 | element 3, asphere |
| 6 | -17.097 | 0.097 | air | asphere |
| 7 | 17.210 | 1.528 | 2.1967 / 25.16 | element 4 |
| 8 | -4.650 | 0.045 | air |  |
| 9 | 1.756 | 1.033 | 1.5370 / 55.98 | element 5, asphere |
| 10 | 1.718 | 0.622 | air | asphere |
| 11 | infinity | 0.4 | 1.5233 / 54.52 | filter or cover glass |
| 12 | infinity | 0.42 | air |  |
| 13 | infinity | 0.4 | 1.5168 / 64.17 | filter or cover glass |
| 14 | infinity | 0.257762 | air |  |
| 15 | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 3 | -146.17 | 7.4573E-02 | -2.8855E-01 | 7.3578E-01 | -1.6599E+00 | 2.7142E+00 | -2.9637E+00 | 2.0259E+00 | -7.8282E-01 | 1.2614E-01 |
| 4 | -246.75 | -2.6948E-02 | -1.1529E-01 | 4.103E-01 | -1.0996E+00 | 1.8509E+00 | -1.9342E+00 | 1.2147E+00 | -4.2032E-01 | 5.892E-02 |
| 5 | -13.647 | -5.5776E-01 | 9.8063E-01 | -1.4217E+00 | 1.5859E+00 | -1.1972E+00 | 5.765E-01 | -1.6527E-01 | 2.4115E-02 | -1.3543E-03 |
| 6 | 55.768 | -2.9621E-01 | 4.4592E-01 | -4.9065E-01 | 4.2854E-01 | -2.5605E-01 | 9.8144E-02 | -2.2999E-02 | 2.9733E-03 | -1.5947E-04 |
| 9 | -6.1285 | 5.1312E-03 | -4.1717E-02 | 2.4938E-02 | -8.4732E-03 | 1.872E-03 | -2.6923E-04 | 2.4251E-05 | -1.2506E-06 | 2.8092E-08 |
| 10 | -1.4019 | -7.1721E-02 | 1.1375E-02 | -9.0791E-05 | -4.1558E-04 | 1.0868E-04 | -1.3844E-05 | 9.7543E-07 | -3.7236E-08 | 4.9189E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.221 | mm | 0.0201 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The table prints 0.38 for the last distance. There the rays do not meet: they come together 0.2513
  behind the last surface, and that distance is used here. The printed one may belong to another
  focus setting or be a misprint.
