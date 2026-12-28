# Wide-angle lens, 17 elements, 14.16 mm, f/1.44

- lens: US12411313B2/example-7
- source: US12411313B2
- example: Example 7, TABLE-US-00025 in text.md
- type: wide-angle lens
- elements: 17
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 14.16
- f_number: 1.44
- half_field_deg: 46.1
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 17 elements and 6 aspheric surfaces. The focal length is 14.16 mm at f/1.44, with a half field
of 46.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 46.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 174.4159 | 2.3 | 1.51633 / 64.06 | element 1, asphere |
| 2 | 29.2936 | 6.2432 | air | asphere |
| 3 | 51.4937 | 0.87 | 1.437 / 95.1 | element 2 |
| 4 | 14.0312 | 9.3818 | air |  |
| 5 | -37.9043 | 0.97 | 1.437 / 95.1 | element 3 |
| 6 | 63.6908 | 6.8493 | 1.91082 / 35.25 | element 4 |
| 7 | -28.7732 | 0.5342 | air |  |
| 8 | -23.5572 | 0.89 | 1.7888 / 28.43 | element 5 |
| 9 | 39.7838 | 2.9697 | 1.87428 / 39.53 | element 6 |
| 10 | -71.3564 | 3.2628 | air |  |
| 11 | infinity | 6.2776 | air | stop |
| 12 | -79.1855 | 2.5 | 1.4971 / 81.56 | element 7, asphere |
| 13 | -45.1424 | 1.1053 | air | asphere |
| 14 | -52.6673 | 0.97 | 1.51832 / 51.57 | element 8 |
| 15 | 29.6944 | 4.3857 | 1.69465 / 56.77 | element 9 |
| 16 | -92.5686 | 3.423 | air |  |
| 17 | 22.7912 | 8.3627 | 1.55032 / 75.5 | element 10 |
| 18 | -22.0853 | 1 | 2.0509 / 26.94 | element 11 |
| 19 | -44.1774 | 0.1002 | air |  |
| 20 | 63.3884 | 3.4734 | 1.95906 / 17.47 | element 12 |
| 21 | -68.4689 | 0.3641 | air |  |
| 22 | 56.2948 | 4.1915 | 1.437 / 95.1 | element 13 |
| 23 | -34.7044 | 0.9 | 1.95906 / 17.47 | element 14 |
| 24 | 72.6306 | 2.1974 | air |  |
| 25 | -291.9501 | 1.32 | 1.8061 / 40.73 | element 15, asphere |
| 26 | 692.5684 | 3.0001 | air | asphere |
| 27 | -121.3798 | 1 | 1.89286 / 20.36 | element 16 |
| 28 | -385.2528 | 1.6979 | 1.497 / 81.54 | element 17 |
| 29 | -90.0784 | 8 | air |  |
| 30 | infinity | 2.85 | 1.5168 / 64.2 |  |
| 31 | infinity | 1.0907 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 0 | 4.3391934E-04 | -8.6601964E-05 | 5.6935655E-06 | 7.0877127E-07 | -1.2256328E-07 | -3.0588423E-10 |
| 2 | 0 | 0 | 3.3575827E-04 | -1.7646975E-05 | -1.0333454E-05 | 1.6170538E-06 | 1.3549184E-07 | -3.8270506E-08 |
| 12 | 0 | 4.3481907E-20 | -2.9817116E-05 | 2.1430763E-06 | -1.1431221E-06 | 1.7247039E-07 | 2.7366801E-08 | -1.1548111E-08 |
| 13 | 0 | -1.392512E-20 | -1.0427903E-05 | -1.0528654E-05 | 2.6241067E-06 | -1.0784278E-08 | -1.1250861E-07 | 1.1513105E-08 |
| 25 | 0 | -4.8874628E-20 | 4.341022E-05 | -2.445034E-05 | 9.503387E-06 | 1.9402365E-09 | -4.9962263E-07 | 4.11996E-08 |
| 26 | 0 | -1.5421629E-19 | 1.3869385E-04 | -2.3102604E-05 | 4.5800546E-07 | 3.2099196E-06 | -5.5141389E-07 | -1.092256E-07 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 1 | 9.6567494E-10 | -3.006622E-11 | -3.9481546E-12 | 2.0951931E-13 | 8.1254985E-15 | -6.5800447E-16 | -4.9821393E-18 |
| 2 | -4.5594198E-10 | 4.6159862E-10 | -7.6743314E-12 | -3.1911957E-12 | 1.0053771E-13 | 1.2783625E-14 | -5.1595347E-16 |
| 12 | 2.4789892E-10 | 2.6519477E-10 | -1.8564696E-11 | -3.2396407E-12 | 3.1721876E-13 | 2.2319274E-14 | -2.6867963E-15 |
| 13 | 2.1330908E-09 | -3.763158E-10 | -1.7054414E-11 | 5.7291657E-12 | -2.0902173E-14 | -4.6906811E-14 | 1.3373325E-15 |
| 25 | 1.0996814E-08 | -1.4371406E-09 | -1.1243033E-10 | 2.2124072E-11 | 3.381656E-13 | -1.7240465E-13 | 2.6640899E-15 |
| 26 | 2.9505518E-08 | 1.2493513E-09 | -7.3175109E-10 | 1.5052641E-11 | 9.3633726E-12 | -5.6462408E-13 | -5.477923E-14 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 1 | 1.0204929E-18 | -8.4582597E-21 | -6.3333312E-22 | 1.1335156E-23 |
| 2 | -2.762806E-17 | 1.2729248E-18 | 2.4950415E-20 | -1.2467505E-21 |
| 12 | -8.2007361E-17 | 1.1693345E-17 | 1.2491683E-19 | -2.1017724E-20 |
| 13 | 1.9948548E-16 | -8.6454384E-18 | -3.4637422E-19 | 1.8335735E-20 |
| 25 | 6.3663344E-16 | -2.0742044E-17 | -7.9853345E-19 | 3.2766899E-20 |
| 26 | 5.6338664E-15 | 4.7128681E-17 | -1.9502253E-17 | 5.555708E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 14.16 | mm | 0.0566 | printed | TABLE-US-00025 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 10.97 | mm | 0.0439 | printed | TABLE-US-00025 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
