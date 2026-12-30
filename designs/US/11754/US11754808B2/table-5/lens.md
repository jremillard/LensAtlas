# Miniature camera lens, 8 elements, 7.14 mm, f/2.1

- lens: US11754808B2/table-5
- source: US11754808B2
- example: Table 5, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.14
- f_number: 2.1
- half_field_deg: 35.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by TOKYO VISIONARY OPTICS CO., LTD. from the patent "Imaging lens". It has 8
elements and 16 aspheric surfaces. The focal length is 7.14 mm at f/2.1, with a half field of 35.5
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number 2.1 (focal length divided by entrance pupil diameter).
- Half field: 35.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.645 | air |  |
| 2 | 2.768 | 0.75 | 1.5445 / 56.4 | element 1, asphere |
| 3 | 13.985 | 0.029 | air | asphere |
| 4 | 3.601 | 0.414 | 1.6707 / 19.2 | element 2, asphere |
| 5 | 2.410 | 0.158 | air | asphere |
| 6 | 7.088 | 0.657 | 1.5445 / 56.4 | element 3, asphere |
| 7 | 53.306 | 0.578 | air | asphere |
| 8 | -8.139 | 0.421 | 1.5445 / 56.4 | element 4, asphere |
| 9 | -14.189 | 0.313 | air | asphere |
| 10 | -8.045 | 0.329 | 1.6707 / 19.2 | element 5, asphere |
| 11 | -25.021 | 0.342 | air | asphere |
| 12 | -10.864 | 0.609 | 1.6142 / 25.6 | element 6, asphere |
| 13 | -9.349 | 0.03 | air | asphere |
| 14 | 2.565 | 0.547 | 1.5348 / 55.7 | element 7, asphere |
| 15 | 4.886 | 0.662 | air | asphere |
| 16 | 6.761 | 0.696 | 1.5348 / 55.7 | element 8, asphere |
| 17 | 2.530 | 1.086 | air | asphere |
| 18 | infinity | 0.21 | 1.5168 / 64.2 | filter or cover glass |
| 19 | infinity | 0.343 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | -0.5374 | 1.285E-02 | -1.657E-02 | 2.785E-02 | -2.679E-02 | 1.611E-02 | -5.91E-03 | 1.241E-03 | -1.244E-04 | 2.895E-06 |
| 3 | 0 | 3.377E-02 | -8.007E-02 | 1.485E-01 | -1.701E-01 | 1.274E-01 | -6.2E-02 | 1.886E-02 | -3.248E-03 | 2.403E-04 |
| 4 | -1.167 | 5.64E-03 | -8.636E-02 | 1.655E-01 | -1.931E-01 | 1.471E-01 | -7.271E-02 | 2.246E-02 | -3.93E-03 | 2.966E-04 |
| 5 | -1.894 | -1.375E-02 | 1.083E-02 | -4.504E-02 | 9.15E-02 | -1.001E-01 | 6.509E-02 | -2.508E-02 | 5.285E-03 | -4.676E-04 |
| 6 | 0 | 2.669E-02 | -3.456E-02 | 8.789E-02 | -1.217E-01 | 1.073E-01 | -6.004E-02 | 2.074E-02 | -4.06E-03 | 3.484E-04 |
| 7 | 0 | 3.635E-03 | 1.395E-02 | -2.536E-02 | 3.71E-02 | -3.282E-02 | 1.768E-02 | -5.536E-03 | 8.839E-04 | -5.221E-05 |
| 8 | 0 | -6.648E-02 | 8.166E-02 | -1.64E-01 | 1.938E-01 | -1.474E-01 | 7.105E-02 | -2.083E-02 | 3.345E-03 | -2.219E-04 |
| 9 | 0 | -5.834E-02 | -3.658E-03 | 5.825E-02 | -1.111E-01 | 1.085E-01 | -6.3E-02 | 2.197E-02 | -4.243E-03 | 3.49E-04 |
| 10 | 0 | -1.619E-01 | 1.741E-01 | -2.071E-01 | 1.76E-01 | -1.02E-01 | 3.901E-02 | -9.345E-03 | 1.288E-03 | -8.055E-05 |
| 11 | 0 | -1.282E-01 | 1.12E-01 | -9.316E-02 | 4.877E-02 | -1.549E-02 | 2.704E-03 | -1.497E-04 | -2.206E-05 | 2.846E-06 |
| 12 | 0 | 2.164E-02 | 2.583E-02 | -3.271E-02 | 1.738E-02 | -5.879E-03 | 1.308E-03 | -1.844E-04 | 1.477E-05 | -5.034E-07 |
| 13 | 0 | -1.232E-02 | 2.129E-02 | -7.383E-03 | 3.126E-04 | 3.787E-04 | -1.105E-04 | 1.447E-05 | -9.52E-07 | 2.543E-08 |
| 14 | -2.175 | -2.573E-02 | 4.96E-03 | -5.292E-03 | 2.051E-03 | -4.222E-04 | 4.948E-05 | -3.204E-06 | 1.04E-07 | -1.279E-09 |
| 15 | 0 | 1.549E-02 | -1.458E-02 | 2.111E-03 | 9.099E-05 | -8.366E-05 | 1.326E-05 | -1.006E-06 | 3.833E-08 | -5.778E-10 |
| 16 | 0.3101 | -1.058E-01 | 3.538E-02 | -7.631E-03 | 1.042E-03 | -8.978E-05 | 4.886E-06 | -1.636E-07 | 3.086E-09 | -2.488E-11 |
| 17 | -9.745 | -5.409E-02 | 1.503E-02 | -3.241E-03 | 4.807E-04 | -4.657E-05 | 2.851E-06 | -1.061E-07 | 2.186E-09 | -1.88E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.14 | mm | 0.0286 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rays in the inner 85 percent of the aperture meet within 7.2 micrometers (rms). Rays at the edge
  of the full aperture do not meet: the aspheric terms are printed with few digits or the aperture
  is smaller in use.
