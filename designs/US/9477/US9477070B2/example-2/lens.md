# Camera lens, 16 elements, 18.55 mm, f/3.61

- lens: US9477070B2/example-2
- source: US9477070B2
- example: Example 2, TABLE-US-00005 in text.md
- type: camera lens
- elements: 16
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 18.55
- f_number: 3.61
- half_field_deg: 42
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has 16
elements and 8 aspheric surfaces. The focal length is 18.55 mm at f/3.61, with a half field of 42
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 120.00002 | 1.61 | 1.84666 / 23.78 | element 1 |
| 2 | 55.50645 | 6.499 | 1.497 / 81.54 | element 2 |
| 3 | -492.96065 | 0.1 | air |  |
| 4 | 47 | 4.568 | 1.72916 / 54.68 | element 3 |
| 5 | 176.23655 | 0.514 | air |  |
| 6 | 216.47589 | 1.25 | 1.85135 / 40.1 | element 4, asphere |
| 7 | 14.98458 | 5.831 | air | asphere |
| 8 | -51.65963 | 0.85 | 1.883 / 40.76 | element 5 |
| 9 | 47.07048 | 0.134 | air |  |
| 10 | 28.62671 | 4.35 | 1.92286 / 18.9 | element 6 |
| 11 | -56.25942 | 3.547 | air |  |
| 12 | -27.93461 | 1 | 1.76802 / 49.24 | element 7, asphere |
| 13 | -1083.83529 | 19.303 | air | asphere |
| 14 | 22.12463 | 3.201 | 1.58313 / 59.38 | element 8, asphere |
| 15 | -149.16912 | 1.3 | air | asphere |
| 16 | infinity | 2.8 | air | stop |
| 17 | 26.7779 | 4.71 | 1.497 / 81.54 | element 9 |
| 18 | -17.2271 | 0.7 | 1.92286 / 20.88 | element 10 |
| 19 | -53.27851 | 2 | air |  |
| 20 | -38.10691 | 2.61 | 2.00069 / 25.46 | element 11 |
| 21 | -17.43044 | 0.8 | 1.673 / 38.15 | element 12 |
| 22 | 45.26521 | 4.801 | air |  |
| 23 | 23.37267 | 4.2 | 1.80139 / 45.45 | element 13, asphere |
| 24 | -30.09455 | 4.5 | air | asphere |
| 25 | -18.16139 | 0.81 | 1.883 / 40.76 | element 14 |
| 26 | 18.11663 | 4.3 | 1.59551 / 39.24 | element 15 |
| 27 | -52.12642 | 2 | air |  |
| 28 | -256.05947 | 2.558 | 1.48749 / 70.23 | element 16 |
| 29 | -64.10153 | 2 | air |  |
| 30 | infinity | 2.85 | 1.5168 / 64.2 |  |
| 31 | infinity | 14.973 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 6 | 0 | 1.1221878E-05 | 1.3518372E-05 | -1.2273453E-07 | -1.2800345E-07 | -1.00094E-09 | 4.5382821E-10 | 2.0141215E-11 |
| 7 | 0 | 3.7568241E-05 | -4.4783144E-06 | 5.5015163E-06 | -4.9023726E-07 | -9.830719E-08 | 1.6472442E-08 | 1.3565016E-10 |
| 12 | 0 | -5.5719315E-05 | 3.3041383E-06 | -1.4374868E-06 | 7.6958093E-07 | -9.1181808E-08 | 6.920873E-09 | -1.7979319E-09 |
| 13 | 0 | -7.3813707E-05 | -1.8557239E-06 | 3.0485097E-06 | -2.339496E-07 | -3.1759756E-08 | 1.6793133E-09 | 4.7871035E-10 |
| 14 | 0 | -5.4463913E-05 | 2.7217724E-05 | -9.0279105E-06 | 1.0062285E-06 | 4.7122689E-09 | -5.2459222E-09 | -2.3321974E-10 |
| 15 | 0 | -3.1093764E-05 | 2.5582496E-05 | -7.5657948E-06 | 7.9789024E-07 | 3.8916177E-08 | -9.8723131E-09 | 5.5172398E-11 |
| 23 | 0 | 7.7671945E-07 | -3.7879275E-06 | -1.7658918E-06 | 4.2726838E-07 | 1.1336356E-08 | -7.8090506E-09 | 6.3169336E-10 |
| 24 | 0 | 4.0260463E-06 | 1.6507691E-05 | 6.2408936E-07 | -1.6406306E-07 | 2.9527378E-08 | 4.7984191E-09 | -1.2461169E-09 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 6 | -9.1055557E-13 | -1.2779444E-13 | 5.5850786E-15 | 0 | 0 | 0 | 0 |
| 7 | -1.5258483E-10 | 6.9768228E-12 | 5.9930734E-15 | 0 | 0 | 0 | 0 |
| 12 | 2.1138684E-10 | -4.113067E-12 | -2.3717264E-13 | -2.0414357E-14 | 1.2195098E-15 | 9.9975217E-16 | -6.3135314E-17 |
| 13 | 3.0410608E-11 | -1.7053609E-12 | -5.6872868E-13 | -9.0627972E-14 | -5.8954125E-15 | 1.1154256E-15 | 2.5026738E-16 |
| 14 | 3.5263815E-11 | 0 | 0 | 0 | 0 | 0 | 0 |
| 15 | 3.0554144E-11 | 0 | 0 | 0 | 0 | 0 | 0 |
| 23 | -1.304631E-11 | 0 | 0 | 0 | 0 | 0 | 0 |
| 24 | 6.5903341E-11 | 0 | 0 | 0 | 0 | 0 | 0 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 6 | 0 | 0 | 0 | 0 |
| 7 | 0 | 0 | 0 | 0 |
| 12 | -6.3543114E-17 | -6.3833114E-18 | 3.4262424E-18 | -2.2411782E-19 |
| 13 | -2.2331601E-17 | -3.5089968E-17 | 8.4394724E-18 | -5.065071E-19 |
| 14 | 0 | 0 | 0 | 0 |
| 15 | 0 | 0 | 0 | 0 |
| 23 | 0 | 0 | 0 | 0 |
| 24 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 18.55 | mm | 0.0742 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
