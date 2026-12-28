# Miniature camera lens, 6 elements, 4.041 mm, f/2.05

- lens: US9488799B2/example-3
- source: US9488799B2
- example: Example 3, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.041
- f_number: 2.05
- half_field_deg: 37.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging device
provided with the same". It has 6 elements and 12 aspheric surfaces. The focal length is 4.041 mm at
f/2.05, with a half field of 37.4 degrees.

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
- Half field: 37.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.125 | air | stop |
| 2 | 1.76608 | 0.598 | 1.54488 / 54.87 | element 1, asphere |
| 3 | -26.63617 | 0.125 | air | asphere |
| 4 | -25.03784 | 0.252 | 1.6335 / 23.62 | element 2, asphere |
| 5 | 3.44253 | 0.228 | air | asphere |
| 6 | 5.81716 | 0.475 | 1.54488 / 54.87 | element 3, asphere |
| 7 | -44.71098 | 0.388 | air | asphere |
| 8 | -3.39412 | 0.367 | 1.54488 / 54.87 | element 4, asphere |
| 9 | -1.18132 | 0.072 | air | asphere |
| 10 | -1.23135 | 0.309 | 1.6335 / 23.62 | element 5, asphere |
| 11 | -1.3914 | 0.38 | air | asphere |
| 12 | -26.18018 | 0.434 | 1.54488 / 54.87 | element 6, asphere |
| 13 | 1.42358 | 0.4 | air | asphere |
| 14 | infinity | 0.21 | 1.51633 / 64.14 |  |
| 15 | infinity | 0.555 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.13480676 | -2.3666956E-02 | 7.1780499E-02 | -2.254995E-01 | 2.9486657E-01 | 6.031048E-01 | -2.9451664E+00 | 3.9452594E+00 |
| 3 | 6.9335908 | 7.0305816E-02 | -1.0369969E+00 | 5.6390125E+00 | -2.3372024E+01 | 7.3681513E+01 | -1.5606966E+02 | 1.9843029E+02 |
| 4 | -2209.192 | -1.2216887E-01 | 1.1624775E-01 | 6.9566819E-01 | -3.1781047E+00 | 7.7485995E+00 | -9.384581E+00 | 3.3690798E+00 |
| 5 | -8.2131765 | -9.7499939E-02 | 9.9974046E-02 | 2.6005238E-01 | -1.03466E-01 | -3.4377695E-01 | 1.0003539E-01 | 5.0383321E-02 |
| 6 | 13.335457 | -2.4607214E-01 | 5.9416433E-01 | -1.8335772E+00 | 3.3037769E+00 | -3.0201529E+00 | 5.9829236E-01 | 2.5676743E+00 |
| 7 | -24.818588 | -2.7078403E-01 | 7.8095009E-01 | -8.330443E-01 | -2.2172647E+00 | 4.889869E+00 | 1.2725475E+00 | -1.0553059E+01 |
| 8 | -287.00852 | -1.0393553E+00 | 1.4199602E+00 | 1.8332498E+00 | -4.7135945E+00 | -1.9300406E+00 | 8.2555882E+00 | -5.3020117E-01 |
| 9 | -0.42258269 | -2.8476765E-01 | 1.9951457E+00 | -1.9491678E+00 | -1.5356965E+00 | 1.5654047E+00 | 1.3235902E+00 | 5.6882826E-01 |
| 10 | -4.2176209 | -2.8598762E-01 | 2.2737947E+00 | -2.7810116E+00 | -9.3047127E-01 | 4.3573922E-02 | 6.0766756E+00 | -5.3402337E+00 |
| 11 | -0.77678523 | 2.4897502E-01 | 2.7157188E-01 | -4.5125878E-01 | -5.8254259E-01 | 8.3771783E-01 | -1.4431005E-01 | 7.6361531E-03 |
| 12 | 7.7413133 | -2.1544704E-01 | 1.2571135E-01 | -1.5226288E-03 | -8.2153944E-02 | 4.381422E-02 | 1.4530883E-02 | -3.3565899E-03 |
| 13 | -5.9501909 | -2.7461297E-01 | 3.0346411E-01 | -1.631193E-01 | 5.3015073E-02 | -3.0092645E-02 | 2.8234074E-02 | -1.6635524E-02 |

| surface | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|
| 2 | -7.0550508E-01 | -3.7696809E+00 | 4.5444978E+00 | -2.2106245E+00 | 3.0160275E-01 | 7.8841914E-02 |
| 3 | -1.1661726E+02 | -2.9588952E+01 | 8.7649862E+01 | -4.3399326E+01 | 1.7287572E+00 | 2.8290813E+00 |
| 4 | 2.5160516E+00 | -3.5020876E+00 | 5.6869631E+00 | -6.5776279E+00 | 2.7293208E+00 | -1.008344E-01 |
| 5 | 3.8445223E-01 | -2.5998297E-01 | -3.1132285E-01 | 3.9874229E-01 | -1.647735E-01 | 2.725069E-02 |
| 6 | -8.3478769E+00 | 1.38039E+01 | -8.8193788E+00 | -2.1369379E+00 | 4.9887823E+00 | -1.6117487E+00 |
| 7 | 6.4839793E+00 | 5.9533886E+00 | -9.8832987E+00 | 5.9302768E+00 | -2.1599897E+00 | 4.2951818E-01 |
| 8 | -4.4606834E+00 | -2.1415539E+00 | -1.5666327E+00 | 1.2923189E+01 | -1.1156254E+01 | 2.8966349E+00 |
| 9 | -2.4805178E+00 | 4.1267019E-01 | 4.8390444E-01 | 4.1582551E-01 | -5.1610315E-01 | 1.2726428E-01 |
| 10 | 1.4510747E-01 | -1.1997976E-01 | 2.6591917E+00 | -2.6746561E+00 | 1.151311E+00 | -2.0355828E-01 |
| 11 | -1.1882101E-01 | 8.9281099E-03 | 4.8932744E-02 | -1.5180646E-02 | -1.7210762E-03 | 8.1909496E-04 |
| 12 | -8.7076341E-03 | 3.7870761E-03 | -7.8475933E-04 | 3.7275244E-04 | -1.27565E-04 | 1.4435124E-05 |
| 13 | 5.8263303E-03 | -1.5551159E-03 | 4.9603147E-04 | -1.6476808E-04 | 3.4136688E-05 | -2.9612422E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.041 | mm | 0.0162 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.094 | mm | 0.006 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
