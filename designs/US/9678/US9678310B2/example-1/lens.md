# Miniature camera lens, 5 elements, 4.01 mm, f/2.6

- lens: US9678310B2/example-1
- source: US9678310B2
- example: Example 1, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.01
- f_number: 2.6
- half_field_deg: 36
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
equipped with the imaging lens". It has 5 elements and 10 aspheric surfaces. The focal length is
4.01 mm at f/2.6, with a half field of 36 degrees.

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
- Half field: 36.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.24 | air | stop |
| 2 | 1.248186 | 0.510022 | 1.544884 / 54.87 | element 1, asphere |
| 3 | -55.853797 | 0.023815 | air | asphere |
| 4 | -71.457835 | 0.297217 | 1.633506 / 23.63 | element 2, asphere |
| 5 | 2.589265 | 0.641525 | air | asphere |
| 6 | -26.018306 | 0.107756 | 1.544884 / 54.87 | element 3, asphere |
| 7 | -4.887691 | 0.550329 | air | asphere |
| 8 | -4.378748 | 0.317276 | 1.633506 / 23.63 | element 4, asphere |
| 9 | -4.50255 | 0.254989 | air | asphere |
| 10 | 3.275584 | 0.462402 | 1.544884 / 54.87 | element 5, asphere |
| 11 | 1.123792 | 0.202904 | air | asphere |
| 12 | infinity | 0.145 | 1.51633 / 64.14 |  |
| 13 | infinity | 0.48394 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 2 | -13.212468 | -3.2010292E-02 | 9.7127463E-01 | -4.1441026E-01 | -2.958123E+00 | 5.7748718E+00 | -4.7691207E+00 | 4.1977E+00 |
| 3 | -221.62782 | -4.6939205E-02 | 3.5840007E-01 | -7.1668262E-01 | -3.0196076E-01 | 3.2844684E+00 | -4.1040752E+00 | -9.6045412E-01 |
| 4 | -777.74382 | 4.4862926E-02 | -2.3154381E-02 | 8.9262055E-02 | 9.9153816E-01 | -4.4232849E+00 | 7.5497582E+00 | -5.8084122E+00 |
| 5 | 8.7876118 | 5.3914158E-02 | -1.220578E-01 | 3.3623397E-01 | 4.7272146E-01 | -3.2661042E+00 | 6.3848549E+00 | -6.4401676E+00 |
| 6 | 718.48813 | -7.4332479E-02 | 2.2903737E-01 | -8.638682E-01 | 8.848014E-01 | 6.0051486E-01 | -2.4844103E+00 | 1.5427055E+00 |
| 7 | -144.48115 | -1.4680435E-02 | -3.2247983E-01 | 1.0341382E+00 | -2.6759111E+00 | 2.3215258E+00 | 1.9188104E+00 | -4.4289849E+00 |
| 8 | -728.99625 | 1.5237198E-01 | -1.0965089E+00 | 2.6778406E+00 | -2.448836E+00 | -5.3397685E-01 | 1.9192393E+00 | -8.3305954E-01 |
| 9 | 2.0001892 | -1.5857648E-01 | 8.3863492E-01 | -1.7144932E+00 | 1.4227139E+00 | 9.605584E-01 | -3.3196842E+00 | 2.1873641E+00 |
| 10 | -36.74711 | -3.330833E-01 | 1.3075487E-01 | -5.4611043E-01 | 6.2320857E-01 | -1.5717115E-01 | -8.0713763E-02 | 3.560199E-03 |
| 11 | -2.8825648 | -1.6713971E-01 | -9.9582938E-01 | 2.7129347E+00 | -3.7539111E+00 | 2.7630021E+00 | -6.1241496E-01 | -4.756727E-01 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 2 | -3.4405023E+00 | -5.0000669E+00 | 9.4270649E+00 | 2.8026655E+00 | -1.304882E+01 | 7.9609525E+00 | -1.3947121E+00 |
| 3 | 2.9706036E+00 | 3.566033E+00 | -2.1148237E+00 | -9.0816066E+00 | 3.3006462E+00 | 1.1218064E+01 | -7.6278734E+00 |
| 4 | 4.8872207E+00 | -1.4014084E+01 | 2.213764E+01 | -1.3506303E+01 | -1.3686354E+00 | 5.8899674E+00 | -2.2744994E+00 |
| 5 | 7.8102425E-01 | 1.3210099E+01 | -2.5460608E+01 | 1.9589246E+01 | -1.2172121E+01 | 1.7384456E+01 | -1.1580743E+01 |
| 6 | 1.0603798E-01 | 3.6771996E-01 | -1.1006658E+00 | -7.2761073E-01 | 3.4862697E+00 | -2.6978835E+00 | 4.79211E-01 |
| 7 | 6.1619829E-01 | 2.1371523E+00 | -8.1536404E-01 | -6.4668408E-01 | 9.485486E-01 | 4.7417804E-01 | -7.7570745E-01 |
| 8 | 1.0221456E+00 | -1.3006852E+00 | 2.1641923E-01 | -3.7471065E-01 | 1.0564631E+00 | -6.2773999E-01 | 1.0266054E-01 |
| 9 | 6.9881886E-01 | -9.5523496E-01 | -3.5502699E-01 | 3.4672168E-01 | 1.8713235E-01 | -1.7830886E-01 | 3.3141578E-02 |
| 10 | 4.3398861E-02 | 1.1828531E-02 | -3.2945535E-02 | 1.3873446E-02 | -2.9634561E-03 | 9.0292501E-04 | -1.8653823E-04 |
| 11 | 2.6601539E-01 | 1.9427965E-02 | -6.3524204E-03 | -3.5187945E-02 | 2.2802501E-02 | -6.1163617E-03 | 6.8179272E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.01 | mm | 0.016 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
