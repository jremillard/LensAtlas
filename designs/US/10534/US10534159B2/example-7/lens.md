# Miniature camera lens, 5 elements, 4.28 mm, f/2.1

- lens: US10534159B2/example-7
- source: US10534159B2
- example: Example 7, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.28
- f_number: 2.1
- half_field_deg: 45.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 5 elements and
12 aspheric surfaces. The focal length is 4.28 mm at f/2.1, with a half field of 45.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 45.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.102 | air | stop |
| 2 | 3.2842 | 0.818 | 1.544 / 55.86 | element 1, asphere |
| 3 | -9.6583 | 0.036 | air | asphere |
| 4 | 55.6585 | 0.24 | 1.65 / 21.54 | element 2, asphere |
| 5 | 7.5914 | 0.364 | air | asphere |
| 6 | 5.4823 | 0.42 | 1.65 / 21.54 | element 3, asphere |
| 7 | 4.216 | 0.194 | air | asphere |
| 8 | -5.1126 | 0.87 | 1.535 / 55.66 | element 4, asphere |
| 9 | -1.513 | 0.119 | air | asphere |
| 10 | infinity | 0.375 | 1.614 / 25.58 | asphere |
| 11 | infinity | 0.272 | air | asphere |
| 12 | 2.8088 | 0.578 | 1.535 / 55.66 | element 5, asphere |
| 13 | 1.1439 | 0.364 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 1.0102 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -2.1081476 | -1.968748E-02 | -7.173498E-03 | -9.544655E-03 | 5.074878E-03 | -3.4335776E-03 | 0 | 0 |
| 3 | 0 | -1.658919E-01 | 3.537262E-01 | -5.351713E-01 | 3.661307E-01 | -9.670061E-02 | 0 | 0 |
| 4 | 0 | -1.464281E-01 | 4.144379E-01 | -5.30487E-01 | 2.074254E-01 | 6.225683E-02 | -5.342522E-02 | 0 |
| 5 | -69.29084 | -6.309049E-02 | 1.40001E-01 | -1.275706E-01 | -4.069779E-02 | 7.295884E-02 | -2.286493E-02 | 0 |
| 6 | 10.45556 | -1.924024E-01 | 1.570928E-01 | -4.914867E-01 | 8.935888E-01 | -9.030658E-01 | 4.589625E-01 | -9.007752E-02 |
| 7 | 0 | -1.355444E-01 | 1.450521E-01 | -2.649665E-01 | 2.744884E-01 | -1.639022E-01 | 5.470187E-02 | -7.614422E-03 |
| 8 | -3.892236 | -6.068542E-02 | 2.657478E-01 | -4.106977E-01 | 3.249729E-01 | -1.386872E-01 | 3.099866E-02 | -2.886353E-03 |
| 9 | -1.938466 | -3.946559E-02 | 8.078422E-02 | -1.175648E-01 | 8.819294E-02 | -3.343953E-02 | 6.446302E-03 | -5.056244E-04 |
| 10 | 0 | 1.706918E-01 | -1.614523E-01 | 4.207507E-02 | 9.213148E-03 | -8.020499E-03 | 1.681096E-03 | -1.169896E-04 |
| 11 | 0 | 2.424001E-01 | -2.537293E-01 | 1.223533E-01 | -3.37054E-02 | 5.332736E-03 | -4.474849E-04 | 1.538052E-05 |
| 12 | -0.2914147 | -1.350359E-01 | 2.311406E-02 | -3.826427E-03 | 1.336893E-03 | -2.767996E-04 | 2.574756E-05 | -8.930800E-07 |
| 13 | -4.427122 | -7.13591E-02 | 2.072399E-02 | -3.647396E-03 | 2.992617E-04 | -7.23199E-07 | -1.462691E-06 | 6.654238E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.28 | mm | 0.0171 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- A16 of surface 8 is printed as "-2.886353E-.03"; the point before the 03 is a misprint.
