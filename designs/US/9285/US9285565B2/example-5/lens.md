# Miniature camera lens, 5 elements, 3.678 mm, f/2.06

- lens: US9285565B2/example-5
- source: US9285565B2
- example: Example 5, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.678
- f_number: 2.06
- half_field_deg: 39.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
equipped with the imaging lens". It has 5 elements and 10 aspheric surfaces. The focal length is
3.678 mm at f/2.06, with a half field of 39.5 degrees.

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
- Half field: 39.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.24 | air | stop |
| 2 | 1.45606 | 0.591 | 1.54488 / 54.87 | element 1, asphere |
| 3 | -15.98841 | 0.098 | air | asphere |
| 4 | -3.01889 | 0.257 | 1.6335 / 23.62 | element 2, asphere |
| 5 | 38.73351 | 0.167 | air | asphere |
| 6 | 2.77785 | 0.26 | 1.6335 / 23.62 | element 3, asphere |
| 7 | 2.56404 | 0.493 | air | asphere |
| 8 | -3.74373 | 0.697 | 1.54488 / 54.87 | element 4, asphere |
| 9 | -1.08733 | 0.423 | air | asphere |
| 10 | -40.0151 | 0.27 | 1.54488 / 54.87 | element 5, asphere |
| 11 | 1.29558 | 0.408 | air | asphere |
| 12 | infinity | 0.21 | 1.51633 / 64.14 |  |
| 13 | infinity | 0.476 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 2 | -2.4180508 | -7.5211705E-02 | -2.1251679E+00 | 2.7391583E+01 | -1.1791393E+02 | 2.3220007E+02 | -1.1741309E+02 | -3.797922E+02 |
| 3 | 8.9746451 | -6.3813358E-02 | 2.1328971E+00 | -1.2702976E+01 | 4.3203448E+01 | -8.8735905E+01 | 8.9709502E+01 | 1.960799E+01 |
| 4 | -28.920396 | 4.4415634E-01 | -8.6568427E-01 | 5.6079672E+00 | -3.0291536E+01 | 8.7462764E+01 | -1.2710565E+02 | 4.1670149E+01 |
| 5 | -11.000009 | 8.0166023E-02 | 1.8268982E+00 | -5.1022353E+00 | 6.3470562E+00 | -2.397905E+01 | 1.0976233E+02 | -2.4107925E+02 |
| 6 | -9.5877685 | -1.5910779E-01 | 2.2253446E-01 | 5.375079E+00 | -4.2013798E+01 | 9.5081562E+01 | 1.8436631E+01 | -3.9800054E+02 |
| 7 | 1.4379309 | -4.0634011E-01 | 1.9185811E+00 | -6.978686E+00 | 2.0135166E+01 | -5.0205393E+01 | 7.9883236E+01 | -4.2688602E+01 |
| 8 | -3.3885361 | -3.7693029E-01 | 5.0111924E+00 | -2.6803313E+01 | 7.078816E+01 | -9.4549041E+01 | 4.8102803E+01 | 1.2634469E+01 |
| 9 | -0.68071303 | 3.6564096E-01 | -1.1564771E+00 | 3.6611389E+00 | -1.0577987E+01 | 2.1869735E+01 | -2.7625184E+01 | 1.7558467E+01 |
| 10 | -10.9975061 | -4.3401328E-01 | -7.7073874E-02 | 1.3905956E+00 | -1.8817012E+00 | 9.5350123E-01 | 5.5240464E-01 | -1.5610039E+00 |
| 11 | -1.22141826 | -8.0341903E-01 | 7.2569203E-01 | 1.5274662E-01 | -6.8706079E-01 | 5.9003604E-01 | -2.7944378E-01 | -6.653023E-04 |

| surface | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|
| 2 | 7.5133849E+02 | -3.142325E+02 | -5.634481E+02 | 8.6182555E+02 | -4.7820162E+02 | 1.0043719E+02 |
| 3 | -1.6030843E+02 | 1.5369653E+02 | -1.4861905E+01 | -6.4780425E+01 | 4.0184962E+01 | -7.1332486E+00 |
| 4 | 1.3909071E+02 | -1.7014603E+02 | -3.7307421E+01 | 2.0550799E+02 | -1.5143285E+02 | 3.7554984E+01 |
| 5 | 2.5846838E+02 | -9.6940944E+01 | -6.331792E+01 | 7.9310735E+01 | -2.7346197E+01 | 2.1147491E+00 |
| 6 | 5.3714506E+02 | -2.2629747E+01 | -3.5838589E+02 | -1.2265521E+01 | 3.3076677E+02 | -1.5422688E+02 |
| 7 | -5.6777262E+01 | 6.2130116E+01 | 7.5269869E+01 | -1.6102566E+02 | 1.0089999E+02 | -2.2279552E+01 |
| 8 | 3.5325571E+00 | -4.294707E+01 | 1.5165252E+01 | 2.9603215E+01 | -2.6786288E+01 | 6.5850181E+00 |
| 9 | 1.5720321E-01 | -8.0554163E+00 | 4.4331679E+00 | -4.511306E-02 | -6.5174105E-01 | 1.5633364E-01 |
| 10 | 1.4435637E+00 | -6.4497097E-01 | 7.664208E-02 | 4.9164334E-02 | -2.0490734E-02 | 2.3762143E-03 |
| 11 | 1.1555031E-01 | -6.8264715E-02 | 4.5537747E-03 | 9.3477641E-03 | -3.4793102E-03 | 3.8881891E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.678 | mm | 0.0147 | printed | TABLE-US-00009 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.022 | mm | 0.006 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
