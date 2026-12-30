# Camera lens, 5 elements, 2.57 mm, f/1.77

- lens: US10451843B2/example-1
- source: US10451843B2
- example: Example 1, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.57
- f_number: 1.77
- half_field_deg: 40
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electronics Co., Ltd. from the patent "Optical lens assembly and
electronic device including the same". It has 5 elements with 9 aspheric surfaces. The focal length
is 2.57 mm at f/1.77, with a half field of 40 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.1615 behind surface 2, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.436 | 1.5448 / 56.05 | element 1, asphere |
| 2 | 5.188 | 0.323 | air | asphere |
| 3 | infinity | -0.13 | air | stop |
| 4 | 1.176 | 0.57 | 1.5448 / 56.05 | element 2, asphere |
| 5 | -3.29 | 0.025 | air | asphere |
| 6 | 3.954 | 0.2 | 1.63972 / 23.52 | element 3, asphere |
| 7 | 1.462 | 0.54 | air |  |
| 8 | -2.019 | 0.558 | 1.5448 / 56.05 | element 4, asphere |
| 9 | -0.571 | 0.025 | air | asphere |
| 10 | 4.521 | 0.34 | 1.5448 / 56.05 | element 5, asphere |
| 11 | 0.58 | 0.279 | air | asphere |
| 12 | infinity | 0.32 | 1.5168 / 64.2 |  |
| 13 | infinity | 0.5309 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -1.20864389E-01 | 4.4009793E-02 | 5.62780228E-01 | -1.991156117E+00 | 3.681797271E+00 | -4.040634724E+00 | 2.624085191E+00 |
| 2 | 0 | -4.34871782E-01 | 8.30064593E-01 | 1.10017326E+00 | -1.527714427E+01 | 5.914639333E+01 | -1.240668707E+02 | 1.499094862E+02 |
| 4 | -0.882221107 | -3.9298463E-01 | 2.24895078E+00 | -1.887050401E+01 | 1.078844751E+02 | -3.856033369E+02 | 8.600948278E+02 | -1.167259025E+03 |
| 5 | -3.121251873 | -2.6628879E-02 | -1.627725892E+00 | 1.279091141E+01 | -6.236233713E+01 | 2.005888279E+02 | -4.20202348E+02 | 5.461770783E+02 |
| 6 | 0 | -6.658106E-03 | -7.5063441E-01 | 3.548966939E+00 | -7.217543263E+00 | 1.832366772E+00 | 1.891866721E+01 | -3.485569703E+01 |
| 8 | 0 | -4.3221787E-02 | -4.65350436E-01 | 1.734367196E+00 | -4.97992594E+00 | 1.308410323E+01 | -1.836279043E+01 | 1.223441959E+01 |
| 9 | -6.18082836 | -1.515481844E+00 | 7.667730336E+00 | -3.068849364E+01 | 8.463073419E+01 | -1.563603438E+02 | 1.89889622E+02 | -1.433290289E+02 |
| 10 | 3.135656941 | -5.32794435E-01 | 9.31193662E-01 | -1.264194021E+00 | 1.350340121E+00 | -1.034329435E+00 | 5.34950465E-01 | -1.76032477E-01 |
| 11 | -5.926118676 | -2.98181401E-01 | 4.4768731E-01 | -5.24126357E-01 | 4.2994465E-01 | -2.40852615E-01 | 8.9443712E-02 | -2.0949122E-02 |

| surface | A18 | A20 |
|---|---|---|
| 1 | -9.30144336E-01 | 1.38274077E-01 |
| 2 | -9.803345939E+01 | 2.698551687E+01 |
| 4 | 8.829519303E+02 | -2.858626377E+02 |
| 5 | -3.976090541E+02 | 1.233218402E+02 |
| 6 | 2.523825752E+01 | -6.768869494E+00 |
| 8 | -3.196718867E+00 | 0 |
| 9 | 6.034770407E+01 | -1.078021256E+01 |
| 10 | 3.313172E-02 | -2.708752E-03 |
| 11 | 2.800061E-03 | -1.63266E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.57 | mm | 0.0103 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The F-number and the field were added in the second check from the text of the patent. The text
  gives the half field as "approximately 40 degrees".
- The aspheric table was read again from the text of the patent in the second check: values of
  surfaces 1, 2, 4, 5, 6, 8, 9, 10 and 11 were missing or had been read wrongly.
