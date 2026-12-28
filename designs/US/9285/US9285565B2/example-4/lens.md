# Miniature camera lens, 5 elements, 3.679 mm, f/2.12

- lens: US9285565B2/example-4
- source: US9285565B2
- example: Example 4, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.679
- f_number: 2.12
- half_field_deg: 38.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
equipped with the imaging lens". It has 5 elements and 10 aspheric surfaces. The focal length is
3.679 mm at f/2.12, with a half field of 38.3 degrees.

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
- Half field: 38.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.2 | air | stop |
| 2 | 1.57014 | 0.583 | 1.54488 / 54.87 | element 1, asphere |
| 3 | -12.84072 | 0.093 | air | asphere |
| 4 | -2.55409 | 0.25 | 1.63894 / 22.97 | element 2, asphere |
| 5 | -12.09109 | 0.142 | air | asphere |
| 6 | 2.29218 | 0.259 | 1.63894 / 22.97 | element 3, asphere |
| 7 | 2.1156 | 0.493 | air | asphere |
| 8 | -3.72045 | 0.574 | 1.54488 / 54.87 | element 4, asphere |
| 9 | -1.24425 | 0.449 | air | asphere |
| 10 | 4.67751 | 0.25 | 1.54488 / 54.87 | element 5, asphere |
| 11 | 1.16961 | 0.408 | air | asphere |
| 12 | infinity | 0.214 | 1.567 / 37.8 |  |
| 13 | infinity | 0.608 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 2 | -3.6319278 | 3.3694258E-01 | -2.0577511E+00 | 7.0507902E+00 | -1.3918987E+01 | 1.9354924E+01 | -8.4955474E+00 | -6.8067479E+01 |
| 3 | -32.674581 | -1.7334077E-01 | 4.3689302E+00 | -3.1391425E+01 | 1.2103174E+02 | -2.706126E+02 | 3.3238482E+02 | -2.0142956E+02 |
| 4 | -28.939377 | 1.437185E-01 | 1.0676579E-01 | -7.6652752E-01 | 2.254861E+00 | -2.3425552E+00 | -8.9511051E+00 | 2.3320179E+01 |
| 5 | -1 | 1.274332E-02 | 1.0168078E+00 | -2.4230067E+00 | -1.7877873E+00 | 1.7387356E+01 | -3.5966557E+01 | 4.6405701E+01 |
| 6 | -5 | -2.3998677E-01 | -2.153705E-02 | 9.8172827E-02 | 1.3308178E-01 | -7.8596574E-01 | 5.9966857E-01 | 8.5863982E-01 |
| 7 | -1 | -1.1659464E-01 | -1.4204389E-01 | 5.1152534E-01 | -2.1014611E+00 | 4.5682229E+00 | -3.5428311E+00 | -1.2645128E+00 |
| 8 | -1.034508409 | -3.6339731E-01 | 7.4375416E+00 | -5.1229989E+01 | 1.9933271E+02 | -4.9271311E+02 | 8.0863087E+02 | -8.5587162E+02 |
| 9 | -0.74757586 | 7.3159072E-01 | -5.9380391E+00 | 2.916476E+01 | -7.6054506E+01 | 1.0026255E+02 | -2.9535786E+01 | -1.0222844E+02 |
| 10 | -99 | -1.77878E-01 | 2.3819691E-02 | 1.1845099E-02 | 7.4806226E-02 | -1.2329567E-01 | 9.1550073E-02 | -1.9526192E-02 |
| 11 | -0.938348987 | -7.3878248E-01 | 8.7204429E-01 | -8.0969055E-01 | 9.810197E-01 | -1.0944352E+00 | 8.0888437E-01 | -3.484193E-01 |

| surface | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|
| 2 | 2.2035393E+02 | -3.0513463E+02 | 1.9337559E+02 | -1.5794536E+01 | -4.2717224E+01 | 1.5727535E+01 |
| 3 | 2.57556E+02 | -9.9260266E+02 | 1.8762662E+03 | -1.8060739E+03 | 8.9114427E+02 | -1.8055395E+02 |
| 4 | 2.7103177E+00 | -4.6785081E+01 | 4.3532123E+00 | 8.9132577E+01 | -9.1423241E+01 | 2.8256714E+01 |
| 5 | -5.6981295E+01 | 6.7596285E+01 | -5.2442509E+01 | 1.5828313E+01 | 3.8447521E+00 | -2.5045468E+00 |
| 6 | 6.6704973E-02 | -1.5455542E+00 | -4.0966844E-01 | 1.7358936E+00 | -7.6552455E-01 | 5.4648365E-02 |
| 7 | 9.8650328E-01 | 6.9364549E+00 | -8.9302211E+00 | 9.687824E-01 | 3.5407993E+00 | -1.4900839E+00 |
| 8 | 4.4183851E+02 | 2.1783056E+02 | -6.1270372E+02 | 5.1325713E+02 | -2.1102013E+02 | 3.5607372E+01 |
| 9 | 1.521915E+02 | -7.5991927E+01 | -1.2823181E+01 | 3.2358028E+01 | -1.4151599E+01 | 2.1492798E+00 |
| 10 | -2.2860995E-02 | 2.1969947E-02 | -8.768916E-03 | 1.7579858E-03 | -1.2344443E-04 | -7.4582198E-06 |
| 11 | 4.9861034E-02 | 3.7816595E-02 | -2.9292149E-02 | 9.9857011E-03 | -1.7847647E-03 | 1.3181772E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.679 | mm | 0.0147 | printed | TABLE-US-00007 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.153 | mm | 0.006 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
