# Camera lens, 15 elements, 16.5 mm, f/4.1

- lens: US10268030B2/example-1
- source: US10268030B2
- example: Example 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 15
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16.5
- f_number: 4.1
- half_field_deg: 42.4
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has 15
elements and 8 aspheric surfaces. The focal length is 16.5 mm at f/4.1, with a half field of 42.4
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
- Half field: 42.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 98.90193 | 1.599 | 1.85896 / 22.73 | element 1 |
| 2 | 58.57248 | 8.683 | 1.72916 / 54.68 | element 2 |
| 3 | 329.36885 | 0.335 | air |  |
| 4 | 60.24169 | 5.933 | 1.72916 / 54.68 | element 3 |
| 5 | 159.25126 | 0.461 | air |  |
| 6 | 172.14995 | 0.699 | 1.85135 / 40.1 | element 4, asphere |
| 7 | 11.64587 | 6.773 | air | asphere |
| 8 | -41.28183 | 0.569 | 1.883 / 40.76 | element 5 |
| 9 | 123.3574 | 0.249 | air |  |
| 10 | 29.0379 | 4.456 | 1.95906 / 17.47 | element 6 |
| 11 | -260.74776 | 10.2 | air |  |
| 12 | 94.43661 | 1.043 | 1.7433 / 49.33 | element 7, asphere |
| 13 | 23.92253 | 5.328 | air | asphere |
| 14 | 16.9166 | 5.237 | 1.62263 / 58.16 | element 8, asphere |
| 15 | -35.64431 | 0.912 | air | asphere |
| 16 | infinity | 2.8 | air | stop |
| 17 | 27.34956 | 4.885 | 1.59522 / 67.73 | element 9 |
| 18 | -16.29082 | 1.197 | 1.92286 / 18.9 | element 10 |
| 19 | -43.17081 | 2.018 | air |  |
| 20 | -300.83907 | 2.017 | 1.95906 / 17.47 | element 11 |
| 21 | -44.25518 | 0.461 | 1.762 / 40.1 | element 12 |
| 22 | 21.42676 | 1.998 | air |  |
| 23 | 85.23245 | 3.847 | 1.58313 / 59.46 | element 13, asphere |
| 24 | -28.0824 | 3.218 | air | asphere |
| 25 | -18.53438 | 1.032 | 1.62588 / 35.7 | element 14 |
| 26 | -81.42896 | 0.977 | air |  |
| 27 | -146.6284 | 3.889 | 2.001 / 29.13 | element 15 |
| 28 | -38.46534 | 10.721 | air |  |
| 29 | infinity | 2.15 | 1.54763 / 54.98 |  |
| 30 | infinity | 1.31 | air |  |
| 31 | infinity | 0.7 | 1.49784 / 54.98 |  |
| 32 | infinity | 1.133 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 6 | -3.0083118 | 7.5534894E-05 | -9.2883707E-06 | 2.508441E-07 | 5.1622741E-09 | 7.5383371E-10 | -8.4480514E-11 | -7.4006341E-13 |
| 7 | -0.84345861 | 1.2539044E-04 | -5.5935617E-06 | -1.895797E-07 | 2.9378459E-08 | 2.1930672E-08 | -3.5897295E-09 | 3.2995545E-11 |
| 12 | -5.0909552 | -5.7299348E-04 | 1.9418574E-05 | 6.4259934E-06 | 6.5113528E-08 | -9.285771E-08 | 6.0924589E-11 | 1.8855007E-10 |
| 13 | 2.831665 | -6.2798527E-04 | 2.0359555E-05 | 7.9346811E-06 | -2.3939865E-07 | -7.4198994E-08 | -1.4889904E-09 | 3.4593708E-10 |
| 14 | -1.28531901 | 4.3222454E-06 | 2.5774397E-06 | -6.2823424E-07 | 1.2369614E-07 | -4.8451718E-09 | -4.5112054E-10 | -4.08808E-11 |
| 15 | 1.3397215 | 4.1449022E-05 | -2.87947E-06 | 7.6708317E-07 | -6.0347324E-08 | -5.3856253E-09 | 1.6817166E-09 | -3.9798962E-11 |
| 23 | 1.4891915 | -5.0753708E-05 | 2.6883165E-06 | -2.8641475E-06 | 5.8946486E-07 | -1.1244435E-07 | 6.1055764E-09 | 7.7872655E-10 |
| 24 | -6.000009 | -2.448385E-05 | -4.78765E-06 | 1.3574474E-06 | -2.6325204E-07 | -2.4245966E-08 | 7.9348495E-09 | -4.7738589E-11 |

| surface | A11 | A12 | A13 | A14 | A15 | A16 | A17 |
|---|---|---|---|---|---|---|---|
| 6 | 3.3199491E-13 | 6.5592361E-15 | -2.2566788E-15 | 6.5269643E-17 | 6.3328072E-19 | -1.4845297E-19 | 1.1948366E-20 |
| 7 | 4.357082E-11 | -5.1863363E-12 | 2.3237787E-13 | -1.5323283E-15 | 2.8644765E-16 | -1.6022999E-17 | 1.4576507E-17 |
| 12 | 4.065713E-11 | 3.7336016E-12 | 4.6576096E-14 | -2.1328413E-14 | -7.0949674E-15 | -1.4893999E-15 | 5.7838906E-17 |
| 13 | 5.80118E-11 | 2.428615E-12 | -2.2544369E-13 | -4.5386293E-14 | -5.6234638E-15 | -3.6145225E-16 | 5.6059735E-17 |
| 14 | 1.0523647E-11 | 6.0742044E-14 | 6.3674841E-14 | -2.8835118E-14 | 3.9742353E-15 | -2.005764E-16 | 5.5456052E-18 |
| 15 | -1.9242162E-11 | 1.3337315E-12 | 5.1476939E-14 | -8.7516777E-15 | 4.570372E-15 | -5.6621862E-16 | -5.6218441E-18 |
| 23 | -2.8950436E-11 | -2.7579738E-11 | 2.9501867E-12 | -2.9572046E-13 | 3.5609351E-14 | -7.0113998E-15 | 2.501082E-16 |
| 24 | -8.6054348E-11 | -1.1580113E-11 | 2.2744276E-12 | 3.3570612E-14 | -4.1708202E-14 | 5.6683642E-15 | 5.875879E-16 |

| surface | A18 | A19 | A20 |
|---|---|---|---|
| 6 | -2.8952807E-22 | 4.3801531E-23 | -2.4096667E-24 |
| 7 | -2.8921148E-18 | 1.3019831E-19 | 3.5764463E-22 |
| 12 | 2.3334582E-17 | 9.4470253E-19 | -2.1120875E-19 |
| 13 | 8.7024018E-18 | 8.0092894E-19 | -1.2979624E-19 |
| 14 | -3.2840782E-18 | 3.6522812E-19 | -7.2289011E-21 |
| 15 | 3.7822516E-18 | -3.2752419E-19 | 2.0436631E-20 |
| 23 | 2.2025883E-16 | 2.2480346E-17 | -6.4230613E-18 |
| 24 | -6.8968309E-17 | -2.1370945E-17 | 2.160993E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.5 | mm | 0.066 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
