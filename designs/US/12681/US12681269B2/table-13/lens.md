# Miniature camera lens, 9 elements, 6.7133 mm, f/1.5

- lens: US12681269B2/table-13
- source: US12681269B2
- example: Table 13, TABLE-US-00013 in text.md
- type: miniature camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.7133
- f_number: 1.5
- half_field_deg: 40.59
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging
system". It has 9 elements and 18 aspheric surfaces. The focal length is 6.7133 mm at f/1.5, with a
half field of 40.59 degrees.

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
- Half field: 40.59 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.037 | 1.164 | 1.544 / 55.99 | element 1, asphere |
| 2 | 12.689 | 0.1 | air | asphere |
| 3 | 4.100 | 0.23 | 1.671 / 19.24 | element 2, asphere |
| 4 | 2.912 | 0.51 | air | asphere |
| 5 | 7.362 | 0.391 | 1.544 / 55.99 | element 3, asphere |
| 6 | 7.920 | 0.161 | air | asphere |
| 7 | 8.517 | 0.253 | 1.544 / 55.99 | element 4, asphere |
| 8 | 23.383 | 0.505 | air | asphere |
| 9 | 162.323 | 0.339 | 1.671 / 19.24 | element 5, asphere |
| 10 | 18.270 | 0.145 | air | asphere |
| 11 | 28.685 | 0.349 | 1.544 / 55.99 | element 6, asphere |
| 12 | -47.709 | 0.42 | air | asphere |
| 13 | 6.876 | 0.39 | 1.614 / 25.94 | element 7, asphere |
| 14 | 11.987 | 0.204 | air | asphere |
| 15 | 4.636 | 0.6 | 1.567 / 37.40 | element 8, asphere |
| 16 | 4.425 | 0.662 | air | asphere |
| 17 | 2.454 | 0.453 | 1.535 / 55.74 | element 9, asphere |
| 18 | 1.598 | 0.341 | air | asphere |
| 19 | infinity | 0.21 | air |  |
| 20 | infinity | 0.79 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 | A22 | A24 | A26 | A28 | A30 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.715 | 3.102E-03 | -3.424E-03 | 1.069E-02 | -1.629E-02 | 1.503E-02 | -9.073E-03 | 3.732E-03 | -1.068E-03 | 2.14E-04 | -2.975E-05 | 2.794E-06 | -1.681E-07 | 5.798E-09 | -8.636E-11 |
| 2 | -10.954 | -2.504E-02 | 5.03E-02 | -6.939E-02 | 7.765E-02 | -7.059E-02 | 4.968E-02 | -2.62E-02 | 1.018E-02 | -2.884E-03 | 5.853E-04 | -8.272E-05 | 7.717E-06 | -4.265E-07 | 1.057E-08 |
| 3 | -11.464 | -4.184E-02 | 8.263E-02 | -1.066E-01 | 1.057E-01 | -8.385E-02 | 5.189E-02 | -2.426E-02 | 8.378E-03 | -2.098E-03 | 3.72E-04 | -4.509E-05 | 3.516E-06 | -1.57E-07 | 3.001E-09 |
| 4 | -4.101 | -2.547E-02 | 3.799E-02 | 4.878E-03 | -1.043E-01 | 1.974E-01 | -2.127E-01 | 1.516E-01 | -7.455E-02 | 2.551E-02 | -5.99E-03 | 9.3E-04 | -8.851E-05 | 4.398E-06 | -7.303E-08 |
| 5 | -23.289 | -6.89E-03 | -2.252E-03 | 2.303E-02 | -5.672E-02 | 8.096E-02 | -7.694E-02 | 5.046E-02 | -2.314E-02 | 7.391E-03 | -1.603E-03 | 2.234E-04 | -1.776E-05 | 5.733E-07 | 4.402E-09 |
| 6 | -89.374 | 1.145E-03 | -4.802E-02 | 1.826E-01 | -4.695E-01 | 8.093E-01 | -9.718E-01 | 8.328E-01 | -5.162E-01 | 2.319E-01 | -7.479E-02 | 1.687E-02 | -2.524E-03 | 2.252E-04 | -9.065E-06 |
| 7 | -73.403 | -1.361E-03 | -7.787E-03 | 1.033E-02 | -1.145E-02 | -8.853E-04 | 1.74E-02 | -2.303E-02 | 1.653E-02 | -7.526E-03 | 2.27E-03 | -4.525E-04 | 5.712E-05 | -4.095E-06 | 1.245E-07 |
| 8 | 69.886 | -8.536E-03 | -8.751E-04 | 4.332E-02 | -1.896E-01 | 4.128E-01 | -5.593E-01 | 5.093E-01 | -3.23E-01 | 1.447E-01 | -4.561E-02 | 9.904E-03 | -1.41E-03 | 1.185E-04 | -4.454E-06 |
| 9 | 0 | -1.836E-02 | -2.8E-02 | 8.706E-02 | -1.515E-01 | 1.868E-01 | -1.732E-01 | 1.218E-01 | -6.435E-02 | 2.507E-02 | -7.033E-03 | 1.373E-03 | -1.765E-04 | 1.338E-05 | -4.527E-07 |
| 10 | 0 | 7.557E-03 | -1.108E-01 | 2.308E-01 | -3.057E-01 | 2.788E-01 | -1.827E-01 | 8.812E-02 | -3.161E-02 | 8.393E-03 | -1.622E-03 | 2.205E-04 | -1.989E-05 | 1.062E-06 | -2.522E-08 |
| 11 | 71.611 | 4.431E-02 | -1.07E-01 | 1.441E-01 | -1.237E-01 | 6.664E-02 | -2.222E-02 | 4.089E-03 | -1.198E-04 | -1.397E-04 | 3.862E-05 | -5.303E-06 | 4.228E-07 | -1.867E-08 | 3.545E-10 |
| 12 | -1.865 | 2.34E-02 | -7.079E-02 | 9.973E-02 | -8.474E-02 | 4.609E-02 | -1.712E-02 | 4.542E-03 | -8.872E-04 | 1.295E-04 | -1.404E-05 | 1.092E-06 | -5.694E-08 | 1.747E-09 | -2.323E-11 |
| 13 | 0 | -3.563E-02 | 1.446E-02 | -1.031E-02 | 1.454E-02 | -1.222E-02 | 6.079E-03 | -1.994E-03 | 4.565E-04 | -7.467E-05 | 8.718E-06 | -7.093E-07 | 3.813E-08 | -1.214E-09 | 1.73E-11 |
| 14 | -10.49 | -4.535E-02 | 2.891E-02 | -2.3E-02 | 1.819E-02 | -9.85E-03 | 3.448E-03 | -8.07E-04 | 1.3E-04 | -1.46E-05 | 1.14E-06 | -6.058E-08 | 2.087E-09 | -4.196E-11 | 3.73E-13 |
| 15 | -6.706 | -7E-03 | 9.489E-03 | -1.288E-02 | 6.427E-03 | -1.952E-03 | 3.814E-04 | -4.676E-05 | 3.179E-06 | -3.421E-08 | -1.473E-08 | 1.463E-09 | -6.912E-11 | 1.719E-12 | -1.808E-14 |
| 16 | -98.962 | 6.623E-02 | -3.893E-02 | 1.389E-02 | -4.029E-03 | 9.208E-04 | -1.576E-04 | 1.959E-05 | -1.743E-06 | 1.103E-07 | -4.912E-09 | 1.503E-10 | -3.005E-12 | 3.537E-14 | -1.86E-16 |
| 17 | -25.407 | -6.38E-02 | 7.915E-03 | 1.768E-03 | -8.81E-04 | 1.764E-04 | -2.193E-05 | 1.866E-06 | -1.128E-07 | 4.889E-09 | -1.508E-10 | 3.231E-12 | -4.562E-14 | 3.813E-16 | -1.428E-18 |
| 18 | -7.317 | -4.619E-02 | 1.051E-02 | -2.017E-03 | 2.687E-04 | -2.104E-05 | 9.841E-07 | -5.336E-08 | 5.782E-09 | -4.868E-10 | 2.461E-11 | -7.57E-13 | 1.404E-14 | -1.449E-16 | 6.421E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.7133 | mm | 0.0269 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent prints the high aspheric terms with few digits. Changing them within their last digit
  moves the rays of the outer field by more than 0.1 mm, so the blur there says nothing about the
  lens.
