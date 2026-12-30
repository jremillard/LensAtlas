# Wide-angle lens, 5 elements, 2.15 mm, f/1.28

- lens: US11525980B2/table-19
- source: US11525980B2
- example: Table 19, TABLE-US-00019 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 2.15
- f_number: 1.28
- half_field_deg: 78.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Zhejiang Sunny Optical Co., Ltd. from the patent "Camera lens group". It has 5
elements and 8 aspheric surfaces. The focal length is 2.15 mm at f/1.28, with a half field of 78.5
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 2500 from surface 1.
- Stop: surface 5.
- F-number 1.28 (focal length divided by entrance pupil diameter).
- Half field: 78.5 degrees.
- Image: surface 16, plane.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -4.7253 | 1.2 | 1.53 / 55.9 | element 1, asphere |
| 2 | infinity | 2.4637 | air | asphere |
| 3 | -8.0825 | 1.2028 | 1.53 / 55.8 | element 2, asphere |
| 4 | 18.6855 | 2.3718 | air | asphere |
| 5 | infinity | 0.3681 | air | stop |
| 6 | -10.1466 | 1.8783 | 1.62 / 23.5 | element 3, asphere |
| 7 | -4.0100 | 0.848 | air | asphere |
| 8 | 8.4132 | 2.5813 | 1.64 / 55.4 | element 4 |
| 9 | -7.8237 | 1.6924 | air |  |
| 10 | 14.4136 | 2.9334 | 1.62 / 23.5 | element 5, asphere |
| 11 | 74.8651 | 0.2732 | air | asphere |
| 12 | infinity | 0.55 | 1.52 / 64.2 | filter or cover glass |
| 13 | infinity | 0.0507 | air |  |
| 14 | infinity | 0.5 | 1.52 / 64.2 | filter or cover glass |
| 15 | infinity | 0.451474 | air |  |
| 16 | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -11.4502 | 1.0937E-03 | -1.9605E-05 | 2.4717E-07 | -2.001E-09 | 9.1486E-12 | -1.6507E-14 | 0 |
| 2 | 87.8544 | 8.224E-03 | -1.099E-03 | 1.1878E-04 | -7.1968E-06 | 2.3973E-07 | -3.2605E-09 | 0 |
| 3 | -13.7954 | 6.597E-03 | -2.0558E-04 | 2.5133E-06 | -2.7821E-07 | 8.2506E-09 | -6.4665E-11 | 0 |
| 4 | 47.0075 | 1.6652E-02 | 1.7172E-03 | -8.2107E-04 | 3.0038E-04 | -5.8674E-05 | 6.6169E-06 | -3.1001E-07 |
| 6 | 7.1912 | -3.4507E-03 | -8.1395E-04 | 4.3947E-04 | -2.7718E-04 | 8.3335E-05 | -1.3157E-05 | 8.0987E-07 |
| 7 | 0.6228 | -4.3996E-04 | 4.3268E-05 | -4.059E-05 | 7.9452E-06 | -8.4803E-07 | 2.3037E-08 | 9.5226E-10 |
| 10 | -36.6214 | -3.3115E-03 | 1.4211E-04 | -2.2087E-04 | 5.918E-05 | -9.2725E-06 | 7.5441E-07 | -2.6198E-08 |
| 11 | -51.9719 | -1.4974E-03 | -5.3869E-04 | 7.6416E-05 | -1.3185E-05 | 1.3096E-06 | -6.4807E-08 | 1.273E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.15 | mm | 0.0386 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The table prints 0.5013 for the last distance. There the rays do not meet: they come together
  0.4515 behind the last surface, and that distance is used here. The printed one may belong to
  another focus setting or be a misprint.
- The patent rounds the indices to two decimals, so the focal length that follows from the table
  (2.118 mm) can differ a little from the printed one.
- Rays in the inner 75 percent of the aperture meet within 3.1 micrometers (rms). Rays at the edge
  of the full aperture do not meet: the aspheric terms are printed with few digits or the aperture
  is smaller in use.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, none,
  5, 6, 7, 8, 9, 10, 11, 12, 13, 14.
