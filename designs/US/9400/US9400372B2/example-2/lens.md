# Miniature camera lens, 5 elements, 3.727 mm, f/2.06

- lens: US9400372B2/example-2
- source: US9400372B2
- example: Example 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.727
- f_number: 2.06
- half_field_deg: 39.19
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
equipped with the imaging lens". It has 5 elements and 10 aspheric surfaces. The focal length is
3.727 mm at f/2.06, with a half field of 39.19 degrees.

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
- Half field: 39.19 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.24 | air | stop |
| 2 | 1.42048 | 0.631 | 1.54488 / 54.87 | element 1, asphere |
| 3 | -12.03216 | 0.093 | air | asphere |
| 4 | -2.35189 | 0.25 | 1.6335 / 23.62 | element 2, asphere |
| 5 | -15.85399 | 0.264 | air | asphere |
| 6 | 5.86443 | 0.251 | 1.6335 / 23.62 | element 3, asphere |
| 7 | 8.52954 | 0.379 | air | asphere |
| 8 | -1.99169 | 0.577 | 1.54488 / 54.87 | element 4, asphere |
| 9 | -1.15622 | 0.497 | air | asphere |
| 10 | 8.15354 | 0.36 | 1.54488 / 54.87 | element 5, asphere |
| 11 | 1.26808 | 0.408 | air | asphere |
| 12 | infinity | 0.21 | 1.51633 / 64.14 |  |
| 13 | infinity | 0.41 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.8250093 | 6.0187145E-01 | -1.1236136E+01 | 7.9379374E+01 | -2.6440639E+02 | 3.6305131E+02 | 1.8406598E+02 | -9.6975384E+02 |
| 3 | -8.1982468 | -2.3751967E-01 | 5.3256838E+00 | -4.2759692E+01 | 1.9149192E+02 | -4.6253743E+02 | 4.1199525E+02 | 6.8553588E+02 |
| 4 | -4.7179221 | 3.1405798E-01 | 1.2740142E+00 | -4.7281485E+00 | -1.2761436E+00 | 3.2799373E+01 | -7.5338273E+01 | 1.0148956E+02 |
| 5 | -7.5201534 | 4.2687117E-01 | 9.7047578E-02 | -2.3815085E+00 | 4.0155805E+00 | 3.11599E+00 | -2.046718E+01 | 2.5710872E+01 |
| 6 | 4.1300872 | 5.4230059E-02 | -3.6934208E-01 | 3.476738E-01 | -4.2767182E+00 | 1.6554719E+01 | -1.5429063E+01 | -3.9435444E+01 |
| 7 | -1.30213015 | -3.1430421E-02 | 4.0607054E-01 | -2.574563E+00 | 8.7412679E+00 | -2.1713974E+01 | 3.1833737E+01 | -1.7558333E+01 |
| 8 | -0.68099656 | -1.0394298E-01 | -1.0091655E+00 | 1.6810339E+01 | -8.0283981E+01 | 1.9210807E+02 | -2.2189174E+02 | -3.5599512E+00 |
| 9 | -1.24833107 | 4.3210747E-01 | -3.5351434E+00 | 1.6952345E+01 | -4.7457842E+01 | 7.8488373E+01 | -6.9937201E+01 | 1.4041085E+01 |
| 10 | 7.7845468 | -3.3751483E-01 | -3.3658825E-02 | 5.2723164E-01 | -4.9138698E-01 | 2.9843927E-01 | -2.0686267E-01 | 4.4733126E-03 |
| 11 | -1.34858579 | -6.0897199E-01 | 2.0859938E-01 | 1.1442684E+00 | -2.2072284E+00 | 2.0978222E+00 | -1.1563791E+00 | 3.1324483E-01 |

| surface | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|
| 2 | -5.5442005E+02 | 5.6279827E+03 | -9.957848E+03 | 8.6950515E+03 | -3.9285563E+03 | 7.3606656E+02 |
| 3 | -2.3199029E+03 | 2.4345224E+03 | -5.2492614E+02 | -1.06675E+03 | 9.2105602E+02 | -2.3285797E+02 |
| 4 | -1.3420517E+02 | 1.4930036E+02 | -3.1749844E+01 | -1.4068569E+02 | 1.496312E+02 | -4.6641213E+01 |
| 5 | -3.1020144E+00 | -1.3913356E+01 | 1.1819218E-01 | 1.3896952E+01 | -9.0085425E+00 | 1.701084E+00 |
| 6 | 9.6894363E+01 | -3.4861053E+01 | -9.0414353E+01 | 1.017489E+02 | -2.7295578E+01 | -3.8703461E+00 |
| 7 | -1.2526331E+01 | 1.5426587E+01 | 7.7661523E+00 | -1.3175765E+01 | 2.1608123E+00 | 1.17985E+00 |
| 8 | 3.6778743E+02 | -4.7674112E+02 | 2.2884046E+02 | 2.6557385E+01 | -6.7043074E+01 | 1.853529E+01 |
| 9 | 3.7111677E+01 | -4.1135217E+01 | 1.7328168E+01 | -1.1871056E+00 | -1.4095774E+00 | 3.4756616E-01 |
| 10 | 1.3461276E-01 | -6.8045543E-02 | -1.1130608E-02 | 1.6770996E-02 | -4.428488E-03 | 3.6894054E-04 |
| 11 | -7.7050477E-03 | 7.0323642E-03 | -2.5487301E-02 | 1.3542164E-02 | -2.9560817E-03 | 2.4139869E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.727 | mm | 0.0149 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 0.956 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
