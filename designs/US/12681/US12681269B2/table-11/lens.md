# Miniature camera lens, 9 elements, 6.6566 mm, f/1.5

- lens: US12681269B2/table-11
- source: US12681269B2
- example: Table 11, TABLE-US-00011 in text.md
- type: miniature camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.6566
- f_number: 1.5
- half_field_deg: 40.8065
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging
system". It has 9 elements and 18 aspheric surfaces. The focal length is 6.6566 mm at f/1.5, with a
half field of 40.8065 degrees.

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
- Half field: 40.8065 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.040 | 1.169 | 1.544 / 55.99 | element 1, asphere |
| 2 | 12.708 | 0.1 | air | asphere |
| 3 | 4.219 | 0.232 | 1.671 / 19.24 | element 2, asphere |
| 4 | 2.962 | 0.506 | air | asphere |
| 5 | 7.444 | 0.39 | 1.544 / 55.99 | element 3, asphere |
| 6 | 7.651 | 0.133 | air | asphere |
| 7 | 8.251 | 0.25 | 1.544 / 55.99 | element 4, asphere |
| 8 | 24.546 | 0.503 | air | asphere |
| 9 | 549.597 | 0.358 | 1.671 / 19.24 | element 5, asphere |
| 10 | 19.896 | 0.129 | air | asphere |
| 11 | 28.581 | 0.355 | 1.544 / 55.99 | element 6, asphere |
| 12 | -50.784 | 0.388 | air | asphere |
| 13 | 6.522 | 0.36 | 1.614 / 25.94 | element 7, asphere |
| 14 | 3.148 | 0.168 | air | asphere |
| 15 | 2.196 | 0.6 | 1.567 / 37.40 | element 8, asphere |
| 16 | 7.353 | 0.841 | air | asphere |
| 17 | 4.601 | 0.42 | 1.535 / 55.74 | element 9, asphere |
| 18 | 1.976 | 0.319 | air | asphere |
| 19 | infinity | 0.21 | air |  |
| 20 | infinity | 0.79 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 | A22 | A24 | A26 | A28 | A30 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.701 | 2.898E-03 | -1.127E-03 | 4.53E-03 | -7.315E-03 | 6.906E-03 | -4.176E-03 | 1.696E-03 | -4.728E-04 | 9.081E-05 | -1.184E-05 | 1.008E-06 | -5.183E-08 | 1.354E-09 | -1.068E-11 |
| 2 | -9.626 | -1.845E-02 | 3.157E-02 | -4.304E-02 | 5.328E-02 | -5.365E-02 | 4.02E-02 | -2.184E-02 | 8.579E-03 | -2.428E-03 | 4.896E-04 | -6.852E-05 | 6.319E-06 | -3.45E-07 | 8.441E-09 |
| 3 | -11.489 | -2.925E-02 | 3.5E-02 | -2.588E-02 | 1.826E-02 | -1.666E-02 | 1.415E-02 | -8.679E-03 | 3.677E-03 | -1.075E-03 | 2.156E-04 | -2.896E-05 | 2.474E-06 | -1.205E-07 | 2.524E-09 |
| 4 | -4.088 | -1.681E-02 | 7.158E-03 | 4.045E-02 | -1.018E-01 | 1.381E-01 | -1.258E-01 | 8.043E-02 | -3.616E-02 | 1.123E-02 | -2.307E-03 | 2.829E-04 | -1.476E-05 | -5.036E-07 | 7.063E-08 |
| 5 | -23.978 | -1.179E-02 | 2.141E-02 | -5.172E-02 | 9.319E-02 | -1.202E-01 | 1.102E-01 | -7.308E-02 | 3.544E-02 | -1.259E-02 | 3.251E-03 | -5.941E-04 | 7.282E-05 | -5.355E-06 | 1.778E-07 |
| 6 | -89.151 | 1.445E-03 | -4.856E-02 | 1.864E-01 | -4.858E-01 | 8.469E-01 | -1.028E+00 | 8.898E-01 | -5.574E-01 | 2.532E-01 | -8.255E-02 | 1.883E-02 | -2.852E-03 | 2.576E-04 | -1.05E-05 |
| 7 | -73.797 | -1.595E-03 | -7.552E-03 | 1.049E-02 | -1.214E-02 | 6.523E-04 | 1.505E-02 | -2.056E-02 | 1.472E-02 | -6.593E-03 | 1.93E-03 | -3.671E-04 | 4.301E-05 | -2.716E-06 | 6.417E-08 |
| 8 | 68.549 | -1.601E-03 | -5.052E-02 | 2.055E-01 | -5.144E-01 | 8.433E-01 | -9.531E-01 | 7.641E-01 | -4.409E-01 | 1.837E-01 | -5.471E-02 | 1.136E-02 | -1.56E-03 | 1.273E-04 | -4.677E-06 |
| 9 | 0 | -1.619E-02 | -3.323E-02 | 1.228E-01 | -2.658E-01 | 3.815E-01 | -3.818E-01 | 2.728E-01 | -1.408E-01 | 5.247E-02 | -1.397E-02 | 2.585E-03 | -3.156E-04 | 2.283E-05 | -7.405E-07 |
| 10 | 0 | -1.238E-02 | -1.544E-02 | 1.593E-02 | -3.511E-03 | -9.276E-03 | 1.215E-02 | -7.949E-03 | 3.393E-03 | -1.024E-03 | 2.249E-04 | -3.564E-05 | 3.875E-06 | -2.577E-07 | 7.843E-09 |
| 11 | 73.805 | 2.371E-02 | -3.62E-02 | 9.039E-03 | 2.507E-02 | -3.7E-02 | 2.645E-02 | -1.191E-02 | 3.632E-03 | -7.698E-04 | 1.137E-04 | -1.148E-05 | 7.555E-07 | -2.919E-08 | 5.019E-10 |
| 12 | 99 | 2.214E-02 | -2.43E-02 | 6.726E-04 | 1.559E-02 | -1.584E-02 | 8.513E-03 | -2.903E-03 | 6.627E-04 | -1.031E-04 | 1.094E-05 | -7.832E-07 | 3.696E-08 | -1.087E-09 | 1.611E-11 |
| 13 | 0 | -4.637E-02 | 5.593E-02 | -5.191E-02 | 3.405E-02 | -1.59E-02 | 5.342E-03 | -1.323E-03 | 2.456E-04 | -3.439E-05 | 3.597E-06 | -2.721E-07 | 1.4E-08 | -4.349E-10 | 6.122E-12 |
| 14 | -23.03 | -7.463E-02 | 6.274E-02 | -4.384E-02 | 2.379E-02 | -9.358E-03 | 2.592E-03 | -5.069E-04 | 7.013E-05 | -6.811E-06 | 4.535E-07 | -1.973E-08 | 5.087E-10 | -6.124E-12 | 9.413E-15 |
| 15 | -7.97 | 7.863E-04 | 8.763E-06 | -6.387E-03 | 4.538E-03 | -1.953E-03 | 5.498E-04 | -1.046E-04 | 1.385E-05 | -1.294E-06 | 8.486E-08 | -3.804E-09 | 1.102E-10 | -1.845E-12 | 1.337E-14 |
| 16 | -98.972 | 6.679E-02 | -3.896E-02 | 1.473E-02 | -4.584E-03 | 1.081E-03 | -1.841E-04 | 2.243E-05 | -1.951E-06 | 1.211E-07 | -5.304E-09 | 1.602E-10 | -3.173E-12 | 3.71E-14 | -1.941E-16 |
| 17 | -31.452 | -7.999E-02 | 1.809E-02 | -1.417E-03 | -2.695E-04 | 9.836E-05 | -1.504E-05 | 1.443E-06 | -9.492E-08 | 4.407E-09 | -1.444E-10 | 3.27E-12 | -4.866E-14 | 4.278E-16 | -1.683E-18 |
| 18 | -6.924 | -4.652E-02 | 9.398E-03 | -5.315E-04 | -2.784E-04 | 8.264E-05 | -1.119E-05 | 9.065E-07 | -4.699E-08 | 1.562E-09 | -3.119E-11 | 2.819E-13 | 1.53E-15 | -5.811E-17 | 3.824E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.6566 | mm | 0.0266 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent prints the high aspheric terms with few digits. Changing them within their last digit
  moves the rays of the outer field by more than 0.1 mm, so the blur there says nothing about the
  lens.
