# Miniature camera lens, 5 elements, 3.73 mm, f/2.77

- lens: US8760775B2/example-4
- source: US8760775B2
- example: Example 4, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.73
- f_number: 2.77
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Fujifilm Corporation from the patent "Imaging lens and imaging apparatus
including the imaging lens". It has 5 elements and 10 aspheric surfaces. The focal length is 3.73 mm
at f/2.77.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number 2.77 (focal length divided by entrance pupil diameter).
- Field: not given.
- Image: surface 13, plane.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.1753 | 0.4477 | 1.533914 / 55.89 | element 1, asphere |
| 2 | 22.2518 | 0.1 | air | asphere |
| 3 | -2.3194 | 0.3499 | 1.633506 / 23.63 | element 2, asphere |
| 4 | -72.0018 | 0.101 | air | asphere |
| 5 | 2.1752 | 0.3998 | 1.533914 / 55.89 | element 3, asphere |
| 6 | 6.1941 | 0.6969 | air | asphere |
| 7 | 30.7427 | 0.4999 | 1.533914 / 55.89 | element 4, asphere |
| 8 | 0.9104 | 0.0999 | air | asphere |
| 9 | 1.1562 | 0.4147 | 1.533914 / 55.89 | element 5, asphere |
| 10 | 2.7105 | 0.4 | air | asphere |
| 11 | infinity | 0.1 | 1.516330 / 64.14 | filter or cover glass |
| 12 | infinity | 0.269333 | air |  |
| 13 | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -15.36427 | -1.305566E-01 | 2.259692E+00 | -3.869336E+00 | -5.539424E+00 | 3.063293E+01 | -8.180389E+00 | -1.427882E+02 | 2.126742E+02 | 7.328874E+01 | -1.772456E+02 | -3.647417E+02 | 5.177154E+02 | 6.546122E+01 | -2.132E+02 |
| 2 | -59.62706 | -8.111611E-02 | 1.118674E+00 | -1.389138E+01 | 8.981746E+01 | -3.427706E+02 | 6.895665E+02 | -1.950859E+02 | -2.249544E+03 | 4.084518E+03 | 1.165498E+03 | -1.278756E+04 | 1.816724E+04 | -1.139714E+04 | 2.786556E+03 |
| 3 | -96.65288 | 1.00504E-01 | -1.844082E+00 | 3.513826E+00 | 5.968492E+00 | -2.673368E+01 | -3.936681E+00 | 2.32891E+02 | -7.824525E+02 | 1.493587E+03 | -1.751806E+03 | 1.040742E+03 | 5.629363E+01 | -4.386803E+02 | 1.724976E+02 |
| 4 | 5.802951 | 1.099639E-02 | -6.990667E-01 | 1.53052E+00 | 1.787896E-01 | 4.532803E+00 | -2.509005E+01 | 2.957493E+01 | 4.764064E+01 | -1.711629E+02 | 1.661509E+02 | 2.215661E+01 | -1.699367E+02 | 1.27736E+02 | -3.288879E+01 |
| 5 | -101 | -3.018269E-02 | 6.937173E-01 | -3.919811E+00 | 7.528534E+00 | -2.178412E+00 | -1.934111E+01 | 4.421978E+01 | -3.035166E+01 | -2.186849E+01 | 7.465394E+00 | 8.755557E+01 | -9.789499E+01 | 1.966413E+01 | 8.579835E+00 |
| 6 | -3.121427 | 1.471759E-02 | -3.676316E-01 | -4.915555E-02 | -9.031315E-01 | 6.572823E+00 | -1.286486E+01 | 1.840248E+01 | -5.249541E+01 | 1.217249E+02 | -1.461356E+02 | 8.914495E+01 | -3.354635E+01 | 1.714179E+01 | -6.609464E+00 |
| 7 | -100.5514 | -1.143146E-01 | 1.240267E-01 | -6.559954E+00 | 3.136872E+01 | -8.74038E+01 | 1.521149E+02 | -1.315753E+02 | -7.864053E+01 | 3.556473E+02 | -3.68301E+02 | 8.939383E+01 | 1.146128E+02 | -9.190485E+01 | 2.030309E+01 |
| 8 | -12.15105 | -5.23502E-01 | -4.640422E-02 | 1.425161E-01 | 7.800811E-01 | -2.566515E+00 | 2.412032E+00 | -1.211501E-01 | -4.786535E-01 | -3.041592E-01 | 2.964309E-02 | 4.804832E-01 | -2.97623E-01 | 4.156107E-02 | 4.46041E-03 |
| 9 | -35.42607 | -8.243404E-02 | -1.072765E+00 | 4.069279E-01 | 1.423043E+00 | -5.826455E-01 | -9.982354E-01 | 5.874552E-01 | 1.693019E-01 | -6.032846E-02 | -1.32639E-01 | 7.022032E-02 | -6.776007E-04 | -5.885038E-03 | 9.8467E-04 |
| 10 | -4.350813 | 3.844524E-03 | -1.052224E+00 | 1.146643E+00 | 9.371776E-01 | -2.315854E+00 | 1.251537E+00 | 7.252635E-02 | -2.689688E-01 | 5.25731E-02 | 3.57745E-02 | -3.880283E-02 | 2.276279E-02 | -7.093172E-03 | 8.658592E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.73 | mm | 0.0149 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The table prints 0.7144 for the last distance. There the rays do not meet: they come together
  0.2693 behind the last surface, and that distance is used here. The printed one may belong to
  another focus setting or be a misprint.
- The conic constants of the table are 1 + K in the formula used here: 1 is taken off. Only so do
  the rays meet.
