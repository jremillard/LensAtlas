# Miniature camera lens, 9 elements, 6.7263 mm, f/1.5

- lens: US12681269B2/table-9
- source: US12681269B2
- example: Table 9, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.7263
- f_number: 1.5
- half_field_deg: 40.5245
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging
system". It has 9 elements and 18 aspheric surfaces. The focal length is 6.7263 mm at f/1.5, with a
half field of 40.5245 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number 1.5 (focal length divided by entrance pupil diameter).
- Half field: 40.5245 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.023 | 1.173 | 1.544 / 55.99 | element 1, asphere |
| 2 | 13.158 | 0.123 | air | asphere |
| 3 | 4.191 | 0.231 | 1.671 / 19.24 | element 2, asphere |
| 4 | 2.893 | 0.494 | air | asphere |
| 5 | 7.322 | 0.404 | 1.544 / 55.99 | element 3, asphere |
| 6 | 7.127 | 0.112 | air | asphere |
| 7 | 7.698 | 0.251 | 1.544 / 55.99 | element 4, asphere |
| 8 | 19.485 | 0.475 | air | asphere |
| 9 | 24.361 | 0.352 | 1.671 / 19.24 | element 5, asphere |
| 10 | 28.536 | 0.207 | air | asphere |
| 11 | -156.205 | 0.33 | 1.544 / 55.99 | element 6, asphere |
| 12 | -64.290 | 0.45 | air | asphere |
| 13 | 6.589 | 0.368 | 1.614 / 25.94 | element 7, asphere |
| 14 | 2.716 | 0.131 | air | asphere |
| 15 | 2.080 | 0.605 | 1.567 / 37.40 | element 8, asphere |
| 16 | 8.620 | 0.772 | air | asphere |
| 17 | 5.520 | 0.431 | 1.535 / 55.74 | element 9, asphere |
| 18 | 2.115 | 0.311 | air | asphere |
| 19 | infinity | 0.21 | air |  |
| 20 | infinity | 0.79 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 | A22 | A24 | A26 | A28 | A30 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.718 | 2.959E-03 | -1.978E-03 | 6.208E-03 | -9.086E-03 | 8.038E-03 | -4.643E-03 | 1.822E-03 | -4.946E-04 | 9.298E-05 | -1.191E-05 | 9.993E-07 | -5.078E-08 | 1.317E-09 | -1.05E-11 |
| 2 | -10.912 | -1.823E-02 | 3.19E-02 | -4.213E-02 | 4.658E-02 | -4.194E-02 | 2.924E-02 | -1.53E-02 | 5.911E-03 | -1.665E-03 | 3.366E-04 | -4.738E-05 | 4.402E-06 | -2.424E-07 | 5.985E-09 |
| 3 | -11.862 | -3.285E-02 | 4.899E-02 | -4.933E-02 | 3.712E-02 | -2.115E-02 | 9.028E-03 | -2.814E-03 | 6.064E-04 | -7.538E-05 | -2E-07 | 2.007E-06 | -3.686E-07 | 3.048E-08 | -1.004E-09 |
| 4 | -4.045 | -2.61E-02 | 4.768E-02 | -5.503E-02 | 4.774E-02 | -3.105E-02 | 1.875E-02 | -1.435E-02 | 1.131E-02 | -6.672E-03 | 2.662E-03 | -6.962E-04 | 1.143E-04 | -1.069E-05 | 4.331E-07 |
| 5 | -21 | -1.188E-02 | 2.252E-02 | -5.279E-02 | 9.442E-02 | -1.235E-01 | 1.161E-01 | -7.902E-02 | 3.909E-02 | -1.405E-02 | 3.63E-03 | -6.576E-04 | 7.93E-05 | -5.707E-06 | 1.851E-07 |
| 6 | -79.229 | 1.54E-03 | -4.64E-02 | 1.817E-01 | -4.811E-01 | 8.432E-01 | -1.024E+00 | 8.853E-01 | -5.531E-01 | 2.503E-01 | -8.127E-02 | 1.844E-02 | -2.776E-03 | 2.491E-04 | -1.008E-05 |
| 7 | -70.836 | -1.477E-03 | -9E-03 | 1.271E-02 | -1.292E-02 | -5.274E-04 | 1.746E-02 | -2.314E-02 | 1.662E-02 | -7.592E-03 | 2.302E-03 | -4.631E-04 | 5.928E-05 | -4.342E-06 | 1.367E-07 |
| 8 | 53.833 | -3.982E-03 | -5.697E-02 | 2.468E-01 | -6.382E-01 | 1.068E+00 | -1.219E+00 | 9.791E-01 | -5.63E-01 | 2.329E-01 | -6.871E-02 | 1.411E-02 | -1.914E-03 | 1.543E-04 | -5.592E-06 |
| 9 | 0 | -2.937E-02 | 5.022E-02 | -1.415E-01 | 2.403E-01 | -2.616E-01 | 1.869E-01 | -8.62E-02 | 2.305E-02 | -1.633E-03 | -1.177E-03 | 4.773E-04 | -8.592E-05 | 7.963E-06 | -3.08E-07 |
| 10 | 0 | 3.306E-03 | -5.781E-02 | 1.401E-01 | -2.492E-01 | 3.084E-01 | -2.666E-01 | 1.633E-01 | -7.161E-02 | 2.254E-02 | -5.04E-03 | 7.809E-04 | -7.959E-05 | 4.796E-06 | -1.293E-07 |
| 11 | -54.114 | 2.782E-02 | -1.929E-02 | -2.507E-02 | 5.852E-02 | -5.72E-02 | 3.466E-02 | -1.429E-02 | 4.141E-03 | -8.517E-04 | 1.235E-04 | -1.233E-05 | 8.054E-07 | -3.096E-08 | 5.304E-10 |
| 12 | -93.969 | 9.153E-03 | 1.849E-02 | -7.039E-02 | 8.84E-02 | -6.602E-02 | 3.296E-02 | -1.154E-02 | 2.89E-03 | -5.211E-04 | 6.718E-05 | -6.054E-06 | 3.629E-07 | -1.303E-08 | 2.124E-10 |
| 13 | 0 | -5.425E-02 | 7.499E-02 | -7.365E-02 | 4.933E-02 | -2.372E-02 | 8.503E-03 | -2.322E-03 | 4.835E-04 | -7.562E-05 | 8.651E-06 | -6.968E-07 | 3.719E-08 | -1.175E-09 | 1.66E-11 |
| 14 | -23.3 | -6.427E-02 | 5.225E-02 | -3.246E-02 | 1.33E-02 | -3.068E-03 | 1.858E-04 | 1.037E-04 | -3.583E-05 | 5.956E-06 | -6.131E-07 | 4.083E-08 | -1.719E-09 | 4.169E-11 | -4.446E-13 |
| 15 | -7.915 | -4.519E-03 | 5.087E-03 | -9.525E-03 | 5.123E-03 | -1.548E-03 | 2.691E-04 | -2.225E-05 | -6.406E-07 | 3.795E-07 | -4.548E-08 | 2.994E-09 | -1.177E-10 | 2.597E-12 | -2.49E-14 |
| 16 | -97.069 | 6.672E-02 | -4.112E-02 | 1.539E-02 | -4.306E-03 | 8.76E-04 | -1.287E-04 | 1.365E-05 | -1.041E-06 | 5.661E-08 | -2.157E-09 | 5.585E-11 | -9.278E-13 | 8.812E-15 | -3.569E-17 |
| 17 | -26.222 | -7.68E-02 | 1.431E-02 | 1.011E-03 | -9.992E-04 | 2.232E-04 | -2.859E-05 | 2.428E-06 | -1.44E-07 | 6.073E-09 | -1.816E-10 | 3.768E-12 | -5.154E-14 | 4.179E-16 | -1.521E-18 |
| 18 | -7.232 | -4.089E-02 | 4.29E-03 | 2.077E-03 | -1.039E-03 | 2.248E-04 | -2.924E-05 | 2.512E-06 | -1.485E-07 | 6.139E-09 | -1.775E-10 | 3.517E-12 | -4.551E-14 | 3.467E-16 | -1.179E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.7263 | mm | 0.0269 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
