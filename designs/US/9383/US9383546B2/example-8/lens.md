# Miniature camera lens, 6 elements, 4.183 mm, f/2.05

- lens: US9383546B2/example-8
- source: US9383546B2
- example: Example 8, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.183
- f_number: 2.05
- half_field_deg: 36.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
equipped with the imaging lens". It has 6 elements and 12 aspheric surfaces. The focal length is
4.183 mm at f/2.05, with a half field of 36.4 degrees.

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
- Half field: 36.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.125 | air | stop |
| 2 | 1.61258 | 0.677 | 1.54488 / 54.87 | element 1, asphere |
| 3 | 1246.00341 | 0.044 | air | asphere |
| 4 | 12.00776 | 0.262 | 1.6335 / 23.62 | element 2, asphere |
| 5 | 3.00831 | 0.383 | air | asphere |
| 6 | -16.53086 | 0.445 | 1.54488 / 54.87 | element 3, asphere |
| 7 | 77.91037 | 0.208 | air | asphere |
| 8 | -6.78938 | 0.378 | 1.54488 / 54.87 | element 4, asphere |
| 9 | -1.63152 | 0.252 | air | asphere |
| 10 | -1.86809 | 0.31 | 1.6335 / 23.62 | element 5, asphere |
| 11 | -2.11189 | 0.511 | air | asphere |
| 12 | -25.24769 | 0.258 | 1.54488 / 54.87 | element 6, asphere |
| 13 | 2.31545 | 0.4 | air | asphere |
| 14 | infinity | 0.21 | 1.51633 / 64.14 |  |
| 15 | infinity | 0.474 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.0747691 | -1.6514676E-01 | 5.0919002E-01 | -1.0368657E-01 | -1.4202673E+00 | 1.0749584E+00 | 3.279323E-02 | 4.3599556E+00 |
| 3 | -1375.8273 | -1.8063472E-01 | -4.0890664E-01 | 8.6721944E-01 | 2.7211842E+00 | -5.7248522E+00 | -4.7518651E+00 | 2.1101593E+01 |
| 4 | -56.496481 | -3.7624782E-01 | 9.4072735E-02 | 1.0410232E+00 | 7.05368E-02 | -1.9873094E+00 | 8.0857958E-01 | -2.5362945E-01 |
| 5 | -8.6648086 | -1.5751571E-01 | 2.5767841E-01 | 2.008831E-01 | -1.8715163E-01 | -2.7683265E-01 | 2.9682253E-01 | 4.5993982E-02 |
| 6 | -267.22789 | -4.3915609E-01 | 1.221538E+00 | -1.7783654E+00 | -2.9313441E+00 | 1.4559393E+01 | -2.3782786E+01 | 2.79902E+01 |
| 7 | 5131.5191 | -3.5727179E-01 | 5.4945592E-01 | -3.5122066E-01 | -1.6926403E+00 | 3.6157968E+00 | -1.361111E+00 | -3.4801574E+00 |
| 8 | -2464.1368 | -5.299101E-01 | 8.5898298E-01 | -3.7639197E-01 | 1.6014392E+00 | -6.6705037E+00 | 8.2917831E+00 | -1.0046638E-01 |
| 9 | -0.66078786 | -5.3084603E-01 | 1.9728318E+00 | -3.1573835E+00 | 1.1455928E+00 | 3.586104E+00 | -2.8691773E+00 | -2.023046E+00 |
| 10 | -3.8955017 | -7.2482746E-01 | 4.735026E-01 | 5.4478938E-01 | -1.0475219E+00 | 1.1306067E+00 | -6.1598456E-01 | -5.7982036E-03 |
| 11 | -1.057525404 | -3.8465691E-01 | 1.0164353E-01 | 4.1816358E-01 | -3.4408111E-01 | 1.1534744E-01 | -8.883934E-02 | 1.3109428E-01 |
| 12 | -30.514479 | -3.3823153E-01 | 1.507373E-01 | 9.0376789E-02 | -5.8552227E-02 | 8.452548E-04 | 3.3187389E-03 | -3.843228E-03 |
| 13 | -7.1795416 | -2.2267169E-01 | 1.7216655E-01 | -4.1130601E-02 | -1.6714672E-02 | 1.9207353E-02 | -8.2021408E-03 | 1.6220945E-04 |

| surface | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|
| 2 | -6.0262232E+00 | -4.6432151E+00 | 8.8365601E+00 | 2.7103021E+00 | -8.3494975E+00 | 3.1385997E+00 |
| 3 | -1.8896394E+01 | 4.064352E+00 | -4.8244853E+00 | 1.493511E+01 | -1.222199E+01 | 3.2291213E+00 |
| 4 | 4.5006372E-02 | 4.2986786E+00 | -4.1662918E+00 | -4.2414176E+00 | 7.2110061E+00 | -2.5751558E+00 |
| 5 | -1.8789581E-01 | 5.1842455E-02 | 1.9785951E-01 | -3.0591644E-01 | 1.8438E-01 | -4.1639441E-02 |
| 6 | -3.9965052E+01 | 5.8780569E+01 | -6.6303012E+01 | 5.4242934E+01 | -2.8819413E+01 | 7.0393027E+00 |
| 7 | 2.7812258E+00 | 2.8697749E+00 | -4.1852289E+00 | 1.3500575E+00 | 5.5312622E-02 | -4.0483258E-02 |
| 8 | -8.9994749E+00 | 7.6424173E+00 | -1.4588885E+00 | -2.494463E-01 | -4.1079958E-01 | 2.3318636E-01 |
| 9 | 1.5899596E-03 | 4.7040805E+00 | -2.2640165E+00 | -2.0571692E+00 | 1.9978195E+00 | -4.6421979E-01 |
| 10 | 1.7924244E-01 | -1.6150089E-01 | 1.3247957E-02 | 1.1827534E-01 | -8.2380024E-02 | 1.6439482E-02 |
| 11 | -9.3098137E-02 | 3.5838105E-02 | -2.4877397E-02 | 2.1727681E-02 | -8.9297869E-03 | 1.3105394E-03 |
| 12 | 6.0980118E-03 | -3.7455123E-03 | 9.5565475E-04 | -3.2799604E-05 | -3.0724085E-05 | 4.4926104E-06 |
| 13 | 1.4219152E-03 | -2.8127442E-04 | -3.025427E-04 | 1.9330522E-04 | -4.5166989E-05 | 3.9393344E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.183 | mm | 0.0167 | printed | TABLE-US-00015 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.012 | mm | 0.006 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
