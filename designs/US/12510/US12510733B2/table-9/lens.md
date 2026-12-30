# Miniature camera lens, 7 elements, 6.312 mm

- lens: US12510733B2/table-9
- source: US12510733B2
- example: Table 9, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.312
- half_field_deg: 42.65
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging
system". It has 7 elements and 14 aspheric surfaces. The focal length is 6.312 mm, with a half field
of 42.65 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 42.65 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.309 | 0.943 | 1.544 / 56.1 | element 1, asphere |
| 2 | 8.262 | 0.135 | air | asphere |
| 3 | 11.269 | 0.23 | 1.680 / 18.4 | element 2, asphere |
| 4 | 5.695 | 0.33 | air | asphere |
| 5 | 18.666 | 0.305 | 1.544 / 56.1 | element 3, asphere |
| 6 | -290.444 | 0.273 | air | asphere |
| 7 | -13.775 | 0.408 | 1.680 / 18.4 | element 4, asphere |
| 8 | -40.591 | 0.418 | air | asphere |
| 9 | 99.986 | 0.3 | 1.614 / 25.9 | element 5, asphere |
| 10 | 29.923 | 0.513 | air | asphere |
| 11 | 3.667 | 0.565 | 1.567 / 38.0 | element 6, asphere |
| 12 | 12.131 | 1.058 | air | asphere |
| 13 | 7.033 | 0.534 | 1.535 / 56.1 | element 7, asphere |
| 14 | 2.009 | 0.264 | air | asphere |
| 15 | infinity | 0.11 | 1.518 / 64.2 | filter or cover glass |
| 16 | infinity | 0.71 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 | A22 | A24 | A26 | A28 | A30 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.376001 | 4.363E-03 | -3.284E-03 | 2.3219E-02 | -5.7964E-02 | 8.6734E-02 | -8.5611E-02 | 5.889E-02 | -2.9172E-02 | 1.0621E-02 | -2.87E-03 | 5.72E-04 | -8.1E-05 | 7E-06 | 0 |
| 2 | 10.303347 | -2.563E-03 | -8.86E-04 | 3.444E-03 | -1.0166E-02 | 4.6107E-02 | -1.16468E-01 | 1.73627E-01 | -1.67667E-01 | 1.0982E-01 | -4.9488E-02 | 1.5163E-02 | -3.024E-03 | 3.55E-04 | -1.9E-05 |
| 3 | 46.504741 | -4.349E-03 | 6.16E-03 | -9.842E-03 | 6.698E-03 | 9.2822E-02 | -3.59681E-01 | 6.66447E-01 | -7.63045E-01 | 5.82682E-01 | -3.03701E-01 | 1.07149E-01 | -2.4545E-02 | 3.301E-03 | -1.98E-04 |
| 4 | 3.784187 | 4.898E-03 | -2.6732E-02 | 9.3836E-02 | -1.7653E-02 | -7.67927E-01 | 2.809649E+00 | -5.482863E+00 | 6.911371E+00 | -5.935821E+00 | 3.511893E+00 | -1.408853E+00 | 3.65628E-01 | -5.5269E-02 | 3.684E-03 |
| 5 | 0 | -2.09E-03 | -1.61867E-01 | 9.95526E-01 | -3.904991E+00 | 1.050928E+01 | -2.0166839E+01 | 2.8184197E+01 | -2.8948247E+01 | 2.1825533E+01 | -1.1928551E+01 | 4.595769E+00 | -1.182924E+00 | 1.82504E-01 | -1.2762E-02 |
| 6 | -99 | -3.5799E-02 | 1.64757E-01 | -1.173932E+00 | 5.357045E+00 | -1.653766E+01 | 3.5697976E+01 | -5.49748E+01 | 6.1022263E+01 | -4.885454E+01 | 2.7916694E+01 | -1.1094104E+01 | 2.910884E+00 | -4.53068E-01 | 3.1663E-02 |
| 7 | 0 | -3.7555E-02 | -2.3236E-02 | 1.88291E-01 | -9.1E-01 | 2.939015E+00 | -6.771744E+00 | 1.1259076E+01 | -1.351255E+01 | 1.1652809E+01 | -7.133274E+00 | 3.020365E+00 | -8.40464E-01 | 1.38236E-01 | -1.0183E-02 |
| 8 | 0 | -3.043E-02 | -2.8277E-02 | 2.06437E-01 | 7.19762E-01 | 1.555829E+00 | -2.28284E+00 | 2.363952E+00 | 1.759879E+00 | 9.46253E-01 | -3.64338E-01 | 9.798E-02 | -1.7483E-02 | 1.861E-03 | -8.9E-05 |
| 9 | 0 | -7.3403E-02 | 4.1E-02 | -2.1723E-02 | 7.592E-03 | -8.5E-03 | 1.9136E-02 | -2.5223E-02 | 2.0211E-02 | -1.0704E-02 | 3.896E-03 | -9.77E-04 | 1.63E-04 | -1.6E-05 | 1E-06 |
| 10 | -48.01645 | -9.7321E-02 | 5.3796E-02 | -3.3884E-02 | 1.5777E-02 | 1.327E-03 | -9.268E-03 | 7.926E-03 | -3.864E-03 | 1.235E-03 | -2.66E-04 | 3.8E-05 | -3E-06 | 0 | 0 |
| 11 | -16.58769 | 4.551E-03 | 1.289E-03 | -1.9958E-02 | 2.0577E-02 | -1.2477E-02 | 5.113E-03 | -1.467E-03 | 2.97E-04 | -4.2E-05 | 4E-06 | 0 | 0 | 0 | 0 |
| 12 | -15.674003 | 2.78E-04 | 1.2647E-02 | -2.1117E-02 | 1.3937E-02 | -5.813E-03 | 1.685E-03 | -3.48E-04 | 5.1E-05 | -5E-06 | 0 | 0 | 0 | 0 | 0 |
| 13 | 1.096943 | -1.48691E-01 | 7.1654E-02 | -2.9231E-02 | 8.913E-03 | -1.934E-03 | 3.03E-04 | -3.5E-05 | 3E-06 | 0 | 0 | 0 | 0 | 0 | 0 |
| 14 | -8.263857 | -6.6389E-02 | 2.9478E-02 | -1.0621E-02 | 2.773E-03 | -5.27E-04 | 7.5E-05 | -8E-06 | 1E-06 | 0 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.312 | mm | 0.0252 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent prints the high aspheric terms with few digits. Changing them within their last digit
  moves the rays of the outer field by more than 0.1 mm, so the blur there says nothing about the
  lens.
