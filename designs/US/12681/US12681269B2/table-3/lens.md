# Miniature camera lens, 9 elements, 6.6566 mm, f/1.5

- lens: US12681269B2/table-3
- source: US12681269B2
- example: Table 3, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.6566
- f_number: 1.5
- half_field_deg: 40.781
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging
system". It has 9 elements and 18 aspheric surfaces. The focal length is 6.6566 mm at f/1.5, with a
half field of 40.781 degrees.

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
- Half field: 40.781 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.038 | 1.165 | 1.544 / 55.99 | element 1, asphere |
| 2 | 12.561 | 0.1 | air | asphere |
| 3 | 4.217 | 0.23 | 1.671 / 19.24 | element 2, asphere |
| 4 | 2.971 | 0.508 | air | asphere |
| 5 | 7.445 | 0.39 | 1.544 / 55.99 | element 3, asphere |
| 6 | 7.274 | 0.127 | air | asphere |
| 7 | 7.802 | 0.25 | 1.544 / 55.99 | element 4, asphere |
| 8 | 24.050 | 0.507 | air | asphere |
| 9 | 619.633 | 0.355 | 1.671 / 19.24 | element 5, asphere |
| 10 | 20.242 | 0.132 | air | asphere |
| 11 | 28.753 | 0.356 | 1.544 / 55.99 | element 6, asphere |
| 12 | -50.077 | 0.396 | air | asphere |
| 13 | 6.526 | 0.36 | 1.614 / 25.94 | element 7, asphere |
| 14 | 3.171 | 0.168 | air | asphere |
| 15 | 2.191 | 0.6 | 1.567 / 37.40 | element 8, asphere |
| 16 | 7.076 | 0.84 | air | asphere |
| 17 | 4.692 | 0.42 | 1.535 / 55.74 | element 9, asphere |
| 18 | 1.992 | 0.315 | air | asphere |
| 19 | infinity | 0.21 | air |  |
| 20 | infinity | 0.79 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 | A22 | A24 | A26 | A28 | A30 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.703 | 2.819E-03 | -8.517E-04 | 4.093E-03 | -6.908E-03 | 6.66E-03 | -4.071E-03 | 1.662E-03 | -4.638E-04 | 8.885E-05 | -1.151E-05 | 9.672E-07 | -4.848E-08 | 1.193E-09 | -7.311E-12 |
| 2 | -10.259 | -1.828E-02 | 3.121E-02 | -4.259E-02 | 5.303E-02 | -5.379E-02 | 4.052E-02 | -2.21E-02 | 8.695E-03 | -2.463E-03 | 4.969E-04 | -6.957E-05 | 6.416E-06 | -3.504E-07 | 8.575E-09 |
| 3 | -11.498 | -2.893E-02 | 3.574E-02 | -2.902E-02 | 2.417E-02 | -2.362E-02 | 1.96E-02 | -1.163E-02 | 4.806E-03 | -1.384E-03 | 2.755E-04 | -3.703E-05 | 3.192E-06 | -1.586E-07 | 3.433E-09 |
| 4 | -4.076 | -1.655E-02 | 8.005E-03 | 3.504E-02 | -8.667E-02 | 1.121E-01 | -9.583E-02 | 5.612E-02 | -2.209E-02 | 5.397E-03 | -5.902E-04 | -6.602E-05 | 3.174E-05 | -4.155E-06 | 1.986E-07 |
| 5 | -24.058 | -1.148E-02 | 1.446E-02 | -2.527E-02 | 3.801E-02 | -4.62E-02 | 4.25E-02 | -2.94E-02 | 1.527E-02 | -5.91E-03 | 1.675E-03 | -3.366E-04 | 4.511E-05 | -3.591E-06 | 1.275E-07 |
| 6 | -88.092 | 1.508E-03 | -4.812E-02 | 1.845E-01 | -4.826E-01 | 8.43E-01 | -1.024E+00 | 8.868E-01 | -5.554E-01 | 2.521E-01 | -8.217E-02 | 1.873E-02 | -2.834E-03 | 2.557E-04 | -1.041E-05 |
| 7 | -71.667 | -1.541E-03 | -7.41E-03 | 1.021E-02 | -1.182E-02 | 1.189E-04 | 1.585E-02 | -2.14E-02 | 1.533E-02 | -6.9E-03 | 2.04E-03 | -3.945E-04 | 4.748E-05 | -3.147E-06 | 8.267E-08 |
| 8 | 73.243 | -5.863E-04 | -5.738E-02 | 2.282E-01 | -5.622E-01 | 9.118E-01 | -1.022E+00 | 8.138E-01 | -4.67E-01 | 1.936E-01 | -5.744E-02 | 1.188E-02 | -1.627E-03 | 1.324E-04 | -4.853E-06 |
| 9 | 0 | -1.505E-02 | -3.658E-02 | 1.238E-01 | -2.568E-01 | 3.616E-01 | -3.59E-01 | 2.562E-01 | -1.325E-01 | 4.956E-02 | -1.325E-02 | 2.463E-03 | -3.021E-04 | 2.194E-05 | -7.141E-07 |
| 10 | 0 | -1.108E-02 | -1.797E-02 | 1.499E-02 | 4.099E-03 | -2.102E-02 | 2.265E-02 | -1.423E-02 | 6.022E-03 | -1.808E-03 | 3.907E-04 | -6.005E-05 | 6.262E-06 | -3.972E-07 | 1.154E-08 |
| 11 | 76.393 | 2.476E-02 | -3.886E-02 | 1.339E-02 | 1.981E-02 | -3.267E-02 | 2.405E-02 | -1.1E-02 | 3.392E-03 | -7.251E-04 | 1.078E-04 | -1.096E-05 | 7.247E-07 | -2.812E-08 | 4.855E-10 |
| 12 | 72.929 | 2.183E-02 | -2.664E-02 | 7.598E-03 | 6.491E-03 | -8.662E-03 | 4.747E-03 | -1.517E-03 | 2.951E-04 | -3.237E-05 | 1.147E-06 | 1.664E-07 | -2.417E-08 | 1.255E-09 | -2.421E-11 |
| 13 | 0 | -4.49E-02 | 5.114E-02 | -4.505E-02 | 2.84E-02 | -1.285E-02 | 4.188E-03 | -1.006E-03 | 1.818E-04 | -2.494E-05 | 2.582E-06 | -1.953E-07 | 1.012E-08 | -3.182E-10 | 4.537E-12 |
| 14 | -22.748 | -7.279E-02 | 5.78E-02 | -3.817E-02 | 2.013E-02 | -7.844E-03 | 2.162E-03 | -4.2E-04 | 5.751E-05 | -5.492E-06 | 3.557E-07 | -1.474E-08 | 3.43E-10 | -2.919E-12 | -1.771E-14 |
| 15 | -7.969 | 2.932E-03 | -3.628E-03 | -3.687E-03 | 3.262E-03 | -1.522E-03 | 4.422E-04 | -8.461E-05 | 1.11E-05 | -1.017E-06 | 6.471E-08 | -2.783E-09 | 7.614E-11 | -1.171E-12 | 7.401E-15 |
| 16 | -99 | 6.892E-02 | -4.153E-02 | 1.61E-02 | -5.023E-03 | 1.174E-03 | -1.981E-04 | 2.39E-05 | -2.063E-06 | 1.272E-07 | -5.54E-09 | 1.665E-10 | -3.283E-12 | 3.823E-14 | -1.993E-16 |
| 17 | -32.979 | -8.183E-02 | 1.979E-02 | -2.013E-03 | -1.487E-04 | 8.167E-05 | -1.334E-05 | 1.311E-06 | -8.709E-08 | 4.056E-09 | -1.328E-10 | 2.999E-12 | -4.444E-14 | 3.887E-16 | -1.52E-18 |
| 18 | -6.881 | -4.935E-02 | 1.138E-02 | -1.264E-03 | -1.012E-04 | 5.318E-05 | -7.751E-06 | 6.204E-07 | -2.985E-08 | 8.218E-10 | -8.413E-12 | -2.054E-13 | 8.409E-15 | -1.157E-16 | 5.984E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.6566 | mm | 0.0266 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent prints the high aspheric terms with few digits. Changing them within their last digit
  moves the rays of the outer field by more than 0.1 mm, so the blur there says nothing about the
  lens.
