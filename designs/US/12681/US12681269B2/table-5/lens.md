# Miniature camera lens, 9 elements, 6.6566 mm, f/1.5

- lens: US12681269B2/table-5
- source: US12681269B2
- example: Table 5, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.6566
- f_number: 1.5
- half_field_deg: 40.8115
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging
system". It has 9 elements and 18 aspheric surfaces. The focal length is 6.6566 mm at f/1.5, with a
half field of 40.8115 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number 1.5 (focal length divided by entrance pupil diameter).
- Half field: 40.8115 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.060 | 1.162 | 1.544 / 55.99 | element 1, asphere |
| 2 | 13.179 | 0.1 | air | asphere |
| 3 | 4.304 | 0.23 | 1.671 / 19.24 | element 2, asphere |
| 4 | 3.043 | 0.504 | air | asphere |
| 5 | 7.557 | 0.39 | 1.544 / 55.99 | element 3, asphere |
| 6 | 5.766 | 0.135 | air | asphere |
| 7 | 6.095 | 0.281 | 1.544 / 55.99 | element 4, asphere |
| 8 | 25.077 | 0.509 | air | asphere |
| 9 | 457.411 | 0.347 | 1.671 / 19.24 | element 5, asphere |
| 10 | 17.977 | 0.132 | air | asphere |
| 11 | 27.710 | 0.353 | 1.544 / 55.99 | element 6, asphere |
| 12 | -104.980 | 0.36 | air | asphere |
| 13 | 6.221 | 0.366 | 1.614 / 25.94 | element 7, asphere |
| 14 | 6.088 | 0.268 | air | asphere |
| 15 | 3.360 | 0.6 | 1.567 / 37.40 | element 8, asphere |
| 16 | 6.950 | 0.737 | air | asphere |
| 17 | 4.484 | 0.42 | 1.535 / 55.74 | element 9, asphere |
| 18 | 1.971 | 0.323 | air | asphere |
| 19 | infinity | 0.21 | air |  |
| 20 | infinity | 0.79 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 | A22 | A24 | A26 | A28 | A30 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.713 | 3.097E-03 | -3.588E-03 | 9.745E-03 | -1.37E-02 | 1.2E-02 | -6.957E-03 | 2.765E-03 | -7.667E-04 | 1.487E-04 | -1.996E-05 | 1.8E-06 | -1.03E-07 | 3.325E-09 | -4.508E-11 |
| 2 | -11.602 | -2.853E-02 | 6.01E-02 | -8.33E-02 | 8.846E-02 | -7.317E-02 | 4.624E-02 | -2.204E-02 | 7.858E-03 | -2.076E-03 | 3.993E-04 | -5.423E-05 | 4.916E-06 | -2.665E-07 | 6.522E-09 |
| 3 | -11.514 | -4.714E-02 | 1.021E-01 | -1.456E-01 | 1.625E-01 | -1.427E-01 | 9.463E-02 | -4.627E-02 | 1.654E-02 | -4.283E-03 | 7.915E-04 | -1.014E-04 | 8.518E-06 | -4.216E-07 | 9.293E-09 |
| 4 | -4.062 | -3.057E-02 | 6.412E-02 | -6.81E-02 | 3.386E-02 | 1.936E-02 | -5.165E-02 | 4.624E-02 | -2.377E-02 | 7.402E-03 | -1.269E-03 | 5.56E-05 | 2.028E-05 | -3.739E-06 | 2.028E-07 |
| 5 | -25.661 | -2.634E-02 | 5.218E-02 | -9.195E-02 | 1.149E-01 | -9.612E-02 | 5.077E-02 | -1.476E-02 | 5.597E-04 | 1.298E-03 | -5.185E-04 | 9.558E-05 | -8.657E-06 | 2.577E-07 | 6.599E-09 |
| 6 | -85.813 | 1.072E-03 | -4.535E-02 | 1.746E-01 | -4.596E-01 | 8.058E-01 | -9.778E-01 | 8.436E-01 | -5.252E-01 | 2.368E-01 | -7.662E-02 | 1.733E-02 | -2.603E-03 | 2.33E-04 | -9.409E-06 |
| 7 | -66.696 | -1.108E-03 | -7.614E-03 | 9.901E-03 | -1.128E-02 | -3.565E-04 | 1.614E-02 | -2.156E-02 | 1.543E-02 | -6.973E-03 | 2.078E-03 | -4.075E-04 | 5.023E-05 | -3.475E-06 | 9.958E-08 |
| 8 | 67.477 | -1.107E-03 | -6.757E-02 | 2.689E-01 | -6.512E-01 | 1.038E+00 | -1.146E+00 | 9.003E-01 | -5.111E-01 | 2.101E-01 | -6.194E-02 | 1.275E-02 | -1.741E-03 | 1.414E-04 | -5.174E-06 |
| 9 | 0 | -7.992E-03 | -7.566E-02 | 2.13E-01 | -3.838E-01 | 4.879E-01 | -4.501E-01 | 3.047E-01 | -1.516E-01 | 5.511E-02 | -1.442E-02 | 2.634E-03 | -3.184E-04 | 2.283E-05 | -7.343E-07 |
| 10 | 0 | 5.361E-03 | -8.246E-02 | 1.481E-01 | -1.855E-01 | 1.731E-01 | -1.212E-01 | 6.336E-02 | -2.448E-02 | 6.901E-03 | -1.391E-03 | 1.938E-04 | -1.762E-05 | 9.342E-07 | -2.17E-08 |
| 11 | 72.955 | 2.936E-02 | -3.432E-02 | -9.291E-03 | 5.31E-02 | -6.046E-02 | 3.92E-02 | -1.67E-02 | 4.91E-03 | -1.014E-03 | 1.467E-04 | -1.457E-05 | 9.457E-07 | -3.611E-08 | 6.146E-10 |
| 12 | 20.748 | -4.088E-04 | 3.1E-02 | -8.309E-02 | 1.012E-01 | -7.642E-02 | 3.884E-02 | -1.381E-02 | 3.497E-03 | -6.348E-04 | 8.203E-05 | -7.375E-06 | 4.391E-07 | -1.558E-08 | 2.498E-10 |
| 13 | 0 | -4.483E-02 | 5.607E-02 | -5.909E-02 | 4.419E-02 | -2.326E-02 | 8.76E-03 | -2.417E-03 | 4.949E-04 | -7.521E-05 | 8.361E-06 | -6.583E-07 | 3.463E-08 | -1.087E-09 | 1.533E-11 |
| 14 | -17.522 | -5.407E-02 | 4E-02 | -3.015E-02 | 1.865E-02 | -8.108E-03 | 2.403E-03 | -4.934E-04 | 7.117E-05 | -7.213E-06 | 5.066E-07 | -2.384E-08 | 7.043E-10 | -1.143E-11 | 7.238E-14 |
| 15 | -7.425 | 2.324E-02 | -3.027E-02 | 1.414E-02 | -5.477E-03 | 1.777E-03 | -4.787E-04 | 1.004E-04 | -1.547E-05 | 1.7E-06 | -1.311E-07 | 6.932E-09 | -2.393E-10 | 4.862E-12 | -4.413E-14 |
| 16 | -99 | 8.02E-02 | -5.451E-02 | 2.197E-02 | -6.49E-03 | 1.402E-03 | -2.205E-04 | 2.516E-05 | -2.075E-06 | 1.229E-07 | -5.164E-09 | 1.499E-10 | -2.859E-12 | 3.22E-14 | -1.624E-16 |
| 17 | -27.653 | -6.661E-02 | 9.792E-03 | 1.187E-03 | -7.74E-04 | 1.634E-04 | -2.082E-05 | 1.802E-06 | -1.104E-07 | 4.846E-09 | -1.515E-10 | 3.293E-12 | -4.72E-14 | 4.009E-16 | -1.526E-18 |
| 18 | -6.65 | -4.186E-02 | 5.562E-03 | 8.389E-04 | -5.917E-04 | 1.345E-04 | -1.752E-05 | 1.47E-06 | -8.326E-08 | 3.242E-09 | -8.65E-11 | 1.541E-12 | -1.731E-14 | 1.084E-16 | -2.766E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.6566 | mm | 0.0266 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent prints the high aspheric terms with few digits. Changing them within their last digit
  moves the rays of the outer field by more than 0.1 mm, so the blur there says nothing about the
  lens.
