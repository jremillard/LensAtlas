# Camera lens, 9 elements, 14.05 mm

- lens: US12422648B2/example-7
- source: US12422648B2
- example: Example 7, TABLE-US-00013 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 14.05
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Imaging lens system". It has 9
elements and 14 aspheric surfaces. The focal length is 14.05 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.042 | 1.5 | 1.5286 / 76.97 | element 1 |
| 2 | 8.997 | 5.112 | air |  |
| 3 | 60.213 | 1.65 | 1.5365 / 55.91 | element 2, asphere |
| 4 | 49.5 | 0.17 | air | asphere |
| 5 | 10.775 | 2.605 | 1.6142 / 25.6 | element 3, asphere |
| 6 | 8.464 | 1.884 | air | asphere |
| 7 | infinity | -0.247 | air | stop |
| 8 | 33.278 | 3.997 | 1.755 / 52.3 | element 4 |
| 9 | -19.393 | 0.15 | air |  |
| 10 | 13.017 | 3.832 | 1.5345 / 55.7 | element 5, asphere |
| 11 | -23.15 | 0.15 | air | asphere |
| 12 | -150 | 1.294 | 1.6397 / 23.53 | element 6, asphere |
| 13 | 11.347 | 1.293 | air | asphere |
| 14 | 37.426 | 4.2 | 1.5443 / 55.9 | element 7, asphere |
| 15 | -15.738 | 1.643 | air | asphere |
| 16 | 17.949 | 2.1 | 1.5365 / 55.91 | element 8, asphere |
| 17 | 9.389 | 0.727 | air | asphere |
| 18 | 17.323 | 2 | 1.5365 / 55.91 | element 9, asphere |
| 19 | 11.056 | 1 | air | asphere |
| 20 | infinity | 1.1 | 1.5168 / 64.17 |  |
| 21 | infinity | 2.232 | air |  |
| 22 | infinity | 1.1 | 1.5168 / 64.17 |  |
| 23 | infinity | 0.015 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | 0 | 6.8189E-04 | -1.8886E-05 | 5.9294E-08 | 1.3735E-09 | 0 | 0 |
| 4 | 0 | 1.1406E-03 | -2.4854E-05 | -4.1073E-07 | 1.5399E-08 | 0 | 0 |
| 5 | 0 | -5.349E-04 | 8.2716E-06 | -5.8905E-07 | 1.5206E-08 | 0 | 0 |
| 6 | 0 | -1.3153E-03 | 3.1957E-05 | -8.1266E-07 | 1.475E-08 | 0 | 0 |
| 10 | 0 | -2.466E-04 | -4.5552E-06 | -7.7364E-09 | 1.4599E-09 | 0 | 0 |
| 11 | 0 | -9.1466E-04 | 2.9061E-05 | -6.632E-07 | 5.7966E-09 | 0 | 0 |
| 12 | 0 | -7.5196E-04 | 4.2724E-05 | -1.0155E-06 | 7.0893E-09 | 0 | 0 |
| 13 | 0 | -4.2305E-04 | 2.1628E-05 | -3.1645E-07 | -1.5741E-09 | 0 | 0 |
| 14 | 0 | -2.8195E-04 | 1.357E-06 | 3.8363E-07 | 1.3415E-10 | -1.35E-10 | 0 |
| 15 | 0 | -4.1374E-04 | 1.8509E-05 | -3.2555E-07 | 8.9512E-09 | -9.72E-11 | 0 |
| 16 | 0 | -1.6717E-03 | 1.6434E-05 | 1.3941E-07 | -8.971E-09 | 8.82E-11 | 0 |
| 17 | 0 | -1.8312E-03 | 1.7326E-05 | -1.144E-07 | 3.3047E-10 | -1.93E-12 | 0 |
| 18 | 0 | -1.9581E-03 | 3.9367E-05 | -3.0992E-07 | 3.6616E-10 | 7.34E-12 | -3.16E-14 |
| 19 | 0 | -1.9962E-03 | 4.4071E-05 | -6.4562E-07 | 5.6467E-09 | -2.68E-11 | 4.36E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 14.05 | mm | 0.0562 | printed | TABLE-US-00013 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -28.9943 | mm | 0.232 | printed | TABLE-US-00013 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -548.0522 | mm | 4.38 | printed | TABLE-US-00013 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -112.5056 | mm | 0.9 | printed | TABLE-US-00013 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 16.7764 | mm | 0.134 | printed | TABLE-US-00013 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 16.1858 | mm | 0.129 | printed | TABLE-US-00013 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -16.4391 | mm | 0.132 | printed | TABLE-US-00013 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 20.9378 | mm | 0.168 | printed | TABLE-US-00013 or the text next to it |
| f_element8 | focal length of element 8 in air |  | -40.1337 | mm | 0.321 | printed | TABLE-US-00013 or the text next to it |
| f_element9 | focal length of element 9 in air |  | -64.1063 | mm | 0.513 | printed | TABLE-US-00013 or the text next to it |
| bf | paraxial focus from the last surface with power |  | 5.447 | mm | 0.0218 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Image height 10.75 mm: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
