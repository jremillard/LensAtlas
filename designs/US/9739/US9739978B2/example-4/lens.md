# Miniature camera lens, 6 elements, 4.91 mm, f/2.19

- lens: US9739978B2/example-4
- source: US9739978B2
- example: Example 4, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.91
- f_number: 2.19
- half_field_deg: 37.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
equipped with the imaging lens". It has 6 elements and 12 aspheric surfaces. The focal length is
4.91 mm at f/2.19, with a half field of 37.1 degrees.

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
- Half field: 37.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.14946 | air | stop |
| 2 | 1.8408 | 0.7489 | 1.54488 / 54.867 | element 1, asphere |
| 3 | -54.54953 | 0.10129 | air | asphere |
| 4 | 5.30867 | 0.22184 | 1.6335 / 23.618 | element 2, asphere |
| 5 | 2.07211 | 0.59445 | air | asphere |
| 6 | 6.9405 | 0.45247 | 1.54488 / 54.867 | element 3, asphere |
| 7 | 62.66474 | 0.50919 | air | asphere |
| 8 | -2.92722 | 0.28406 | 1.54488 / 54.867 | element 4, asphere |
| 9 | -3.35058 | 0.07695 | air | asphere |
| 10 | -165.67545 | 0.40506 | 1.6335 / 23.618 | element 5, asphere |
| 11 | -3.23498 | 0.31236 | air | asphere |
| 12 | -118.64521 | 0.56796 | 1.54488 / 54.867 | element 6, asphere |
| 13 | 1.65616 | 0.47831 | air | asphere |
| 14 | infinity | 0.25111 | 1.51633 / 64.141 |  |
| 15 | infinity | 0.44713 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.0706328 | -9.9477431E-02 | 6.1876552E-01 | -1.6992018E+00 | 1.7225353E+00 | 1.5376895E+00 | -5.9965506E+00 | 6.1601205E+00 |
| 3 | -3095.8321 | -1.1429814E-01 | 5.1408333E-01 | -4.8444377E+00 | 2.2965448E+01 | -5.8328695E+01 | 8.7592769E+01 | -7.8887784E+01 |
| 4 | -47.59441 | -1.9797265E-01 | 3.2236729E-01 | -3.2925955E+00 | 1.7150529E+01 | -4.0476016E+01 | 4.9038421E+01 | -2.3655125E+01 |
| 5 | -8.3261664 | -4.3375934E-02 | -1.6506388E-01 | 6.8287537E-01 | -5.2396005E-01 | 1.3512965E+00 | -4.7029179E+00 | 5.0420182E+00 |
| 6 | 17.706947 | -1.1365904E-01 | 4.5090544E-02 | 8.6031257E-01 | -5.0135708E+00 | 1.2287961E+01 | -1.5183273E+01 | 6.772498E+00 |
| 7 | 8.9678104 | -7.6123773E-02 | 8.4131971E-02 | -3.4172274E-01 | 3.0100695E-01 | 3.5830958E-01 | -7.1541325E-01 | -1.1390427E-01 |
| 8 | -167.45889 | -9.5455106E-01 | 1.2485834E+00 | 3.9243408E+00 | -1.6066542E+01 | 2.1426461E+01 | -5.176808E+00 | -1.9765639E+01 |
| 9 | -0.49844571 | -5.3368638E-01 | 6.0761272E-01 | -5.2888342E-01 | 1.4271801E+00 | -1.9560945E+00 | 5.7243605E-01 | 1.4539025E+00 |
| 10 | -3.8138469 | -4.391287E-01 | 6.7258941E-01 | -1.3117908E+00 | 2.9940539E+00 | -3.8873046E+00 | 2.7044941E+00 | -9.1645762E-01 |
| 11 | -0.940025459 | 8.0764669E-02 | -1.1531864E-01 | 2.2727365E-01 | -5.3212918E-01 | 6.4187213E-01 | -3.7395626E-01 | 8.8965682E-02 |
| 12 | 4.4993985 | -1.4310577E-01 | 7.9484691E-02 | -7.5229978E-02 | 1.464498E-01 | -1.6465352E-01 | 1.0506315E-01 | -3.357135E-02 |
| 13 | -6.976805 | -1.493931E-01 | 1.0601661E-01 | -3.0516148E-03 | -3.1045859E-02 | 1.400495E-02 | 4.4882503E-04 | -2.2819168E-03 |

| surface | A11 | A12 | A13 | A14 |
|---|---|---|---|---|
| 2 | -2.0275173E+00 | -9.5273122E-01 | 9.1872164E-01 | -2.0220737E-01 |
| 3 | 3.9309282E+01 | -7.2647659E+00 | -1.6919192E+00 | 7.1138245E-01 |
| 4 | -1.2404877E+01 | 2.3261148E+01 | -1.1994606E+01 | 2.2245623E+00 |
| 5 | 1.9793539E+00 | -8.1051572E+00 | 6.0802884E+00 | -1.5392376E+00 |
| 6 | 5.8423985E+00 | -9.7298772E+00 | 5.1591549E+00 | -1.0040108E+00 |
| 7 | 8.7213604E-01 | -4.7823457E-01 | -4.6858103E-02 | 6.660248E-02 |
| 8 | 2.7193337E+01 | -1.6144137E+01 | 4.6877375E+00 | -5.3304615E-01 |
| 9 | -1.9610001E+00 | 1.0962766E+00 | -2.9816315E-01 | 3.2185241E-02 |
| 10 | 3.3290417E-02 | 8.1386449E-02 | -2.5285091E-02 | 2.473683E-03 |
| 11 | 6.9465451E-03 | -7.4771907E-03 | 1.0942251E-03 | -1.7027577E-05 |
| 12 | 1.7579609E-03 | 2.0233015E-03 | -5.5208622E-04 | 4.4879942E-05 |
| 13 | 8.0408103E-04 | -1.4562265E-04 | 2.2134338E-05 | -2.3804484E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.91 | mm | 0.0196 | printed | TABLE-US-00007 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.09 | mm | 0.006 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
