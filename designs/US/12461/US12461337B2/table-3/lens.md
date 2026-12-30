# Wide-angle lens, 5 elements, 2.74 mm, f/2

- lens: US12461337B2/table-3
- source: US12461337B2
- example: Table 3, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.74
- f_number: 2
- half_field_deg: 53.62
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Zhejiang Sunny Optics Co., Ltd from the patent "Optical imaging lens assembly".
It has 5 elements and 10 aspheric surfaces. The focal length is 2.74 mm at f/2, with a half field of
53.62 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- F-number 2 (focal length divided by entrance pupil diameter).
- Half field: 53.62 degrees.
- Image: surface 14, plane.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.9730 | 0.4283 | 1.64 / 20.4 | element 1, asphere |
| 2 | 1.8034 | 0.4966 | air | asphere |
| 3 | infinity | 0.1 | air | stop |
| 4 | -5.5299 | 0.85 | 1.76 / 49.6 | element 2, asphere |
| 5 | -2.0146 | 0.1221 | air | asphere |
| 6 | 24.1803 | 0.7219 | 1.64 / 20.4 | element 3, asphere |
| 7 | -4.2508 | 0.6504 | air | asphere |
| 8 | -1.7654 | 0.4938 | 1.64 / 20.4 | element 4, asphere |
| 9 | -3.6176 | 0.2066 | air | asphere |
| 10 | 1.4129 | 0.9481 | 1.64 / 20.4 | element 5, asphere |
| 11 | 1.5859 | 0.5671 | air | asphere |
| 12 | infinity | 0.21 | 1.51 / 64.2 | filter or cover glass |
| 13 | infinity | 0.459632 | air |  |
| 14 | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -11.4529 | 5.4401E-02 | -5.5841E-02 | 9.2067E-02 | -1.4329E-01 | 1.3359E-01 | -6.8319E-02 | 1.4154E-02 | 0 | 0 |
| 2 | -4.5747 | 1.0295E-01 | -1.0083E-01 | 2.4369E-01 | -7.6586E-01 | 1.3269E+00 | -1.3546E+00 | 5.5573E-01 | 0 | 0 |
| 4 | 0 | -7.0296E-02 | -1.087E+00 | 1.5162E+01 | -1.2684E+02 | 6.3555E+02 | -1.9527E+03 | 3.6E+03 | -3.6556E+03 | 1.5715E+03 |
| 5 | 1.2802 | -2.2818E-02 | -6.0442E-02 | 3.0262E-01 | -8.8341E-01 | 1.8155E+00 | -2.5881E+00 | 2.3533E+00 | -1.2E+00 | 2.5945E-01 |
| 6 | -90 | -1.2311E-03 | -4.9406E-02 | 1.7398E-01 | -2.8269E-01 | 2.5216E-01 | -1.3485E-01 | 4.2904E-02 | -6.9843E-03 | 3.5052E-04 |
| 7 | 4.76 | -5.6238E-03 | -2.3977E-02 | -2.29E-02 | 1.2852E-01 | -2.2015E-01 | 1.9162E-01 | -9.273E-02 | 2.4105E-02 | -2.6391E-03 |
| 8 | 0.2503 | 1.4239E-01 | -1.5511E-01 | 1.1938E-01 | 7.0974E-02 | -1.923E-01 | 1.384E-01 | -4.3778E-02 | 5.2888E-03 | -2.0882E-05 |
| 9 | -1.8408 | -1.8809E-01 | 3.2799E-01 | -5.0823E-01 | 6.4864E-01 | -5.5098E-01 | 3.0259E-01 | -1.0514E-01 | 2.1439E-02 | -1.9795E-03 |
| 10 | -8.6845 | 2.5721E-02 | -1.6337E-01 | 1.7776E-01 | -1.1382E-01 | 4.8473E-02 | -1.3895E-02 | 2.5087E-03 | -2.3766E-04 | 6.9873E-06 |
| 11 | -0.5898 | -8.4338E-02 | -6.4963E-02 | 8.8606E-02 | -5.6276E-02 | 2.1927E-02 | -5.4619E-03 | 8.4121E-04 | -7.2539E-05 | 2.6567E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.74 | mm | 0.0126 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 53.62 deg | 2.5 | mm | 0.05 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The table prints 0.605 for the last distance. There the rays do not meet: they come together
  0.4596 behind the last surface, and that distance is used here. The printed one may belong to
  another focus setting or be a misprint.
- The patent rounds the indices to two decimals, so the focal length that follows from the table
  (2.733 mm) can differ a little from the printed one.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, none, 3, 4,
  5, 6, 7, 8, 9, 10, 11, 12.
