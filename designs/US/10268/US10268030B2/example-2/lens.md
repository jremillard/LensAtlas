# Camera lens, 15 elements, 16.5 mm, f/4.1

- lens: US10268030B2/example-2
- source: US10268030B2
- example: Example 2, TABLE-US-00005 in text.md
- type: camera lens
- elements: 15
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16.5
- f_number: 4.1
- half_field_deg: 42.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has 15
elements and 8 aspheric surfaces. The focal length is 16.5 mm at f/4.1, with a half field of 42.5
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
- Half field: 42.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 97.13652 | 1.589 | 1.85896 / 22.73 | element 1 |
| 2 | 53.80591 | 8.968 | 1.72916 / 54.68 | element 2 |
| 3 | 244.91302 | 0.326 | air |  |
| 4 | 60.37398 | 5.974 | 1.81464 / 46.54 | element 3 |
| 5 | 164.62029 | 0.443 | air |  |
| 6 | 179.92179 | 0.799 | 1.85135 / 40.1 | element 4, asphere |
| 7 | 11.60839 | 6.873 | air | asphere |
| 8 | -36.68898 | 0.714 | 1.883 / 40.76 | element 5 |
| 9 | 361.09159 | 0.234 | air |  |
| 10 | 32.48755 | 4.251 | 1.95906 / 17.47 | element 6 |
| 11 | -169.7726 | 9.991 | air |  |
| 12 | 107.33744 | 1.055 | 1.7433 / 49.33 | element 7, asphere |
| 13 | 24.13566 | 5.396 | air | asphere |
| 14 | 16.74813 | 5.264 | 1.62263 / 58.16 | element 8, asphere |
| 15 | -36.13258 | 0.821 | air | asphere |
| 16 | infinity | 2.8 | air | stop |
| 17 | 27.18067 | 4.873 | 1.59522 / 67.73 | element 9 |
| 18 | -16.3274 | 0.636 | 1.92286 / 18.9 | element 10 |
| 19 | -44.41501 | 1.98 | air |  |
| 20 | -208.22372 | 2.05 | 1.95906 / 17.47 | element 11 |
| 21 | -39.90988 | 0.713 | 1.762 / 40.1 | element 12 |
| 22 | 22.36812 | 1.998 | air |  |
| 23 | 88.57659 | 3.209 | 1.58313 / 59.46 | element 13, asphere |
| 24 | -28.42502 | 3.115 | air | asphere |
| 25 | -16.04242 | 2.477 | 1.5784 / 40.3 | element 14 |
| 26 | -59.79531 | 0.983 | air |  |
| 27 | 2709.4701 | 3.481 | 1.88775 / 39.23 | element 15 |
| 28 | -44.59036 | 10.684 | air |  |
| 29 | infinity | 2.15 | 1.54763 / 54.98 |  |
| 30 | infinity | 1.31 | air |  |
| 31 | infinity | 0.7 | 1.49784 / 54.98 |  |
| 32 | infinity | 1.135 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 6 | 3.3229241 | 7.7550727E-05 | -9.2533072E-06 | 2.5256423E-07 | 4.9384505E-09 | 7.3011539E-10 | -8.4845035E-11 | -7.3762995E-13 |
| 7 | -0.87023998 | 1.252804E-04 | -5.0934588E-06 | -2.0061886E-07 | 1.9195236E-08 | 2.3124845E-08 | -3.596198E-09 | 3.1573377E-11 |
| 12 | 1.6529883 | -5.7779094E-04 | 1.9849023E-05 | 6.40432E-06 | 3.7282497E-08 | -8.7914464E-08 | 1.1066457E-12 | 1.9331963E-10 |
| 13 | 2.9900188 | -6.3089944E-04 | 2.027439E-05 | 7.9796423E-06 | -2.5327161E-07 | -7.3661669E-08 | -1.3757677E-09 | 3.566412E-10 |
| 14 | -1.19436869 | 7.8588153E-06 | 1.6792251E-06 | -5.844331E-07 | 1.2972603E-07 | -5.2672711E-09 | -5.0786013E-10 | -4.0749763E-11 |
| 15 | 0.0952265 | 3.9685502E-05 | -3.1309309E-06 | 7.8106003E-07 | -5.5802478E-08 | -6.5517697E-09 | 1.7404813E-09 | -4.3660392E-11 |
| 23 | -6.0000088 | -3.7541666E-05 | 5.7260604E-06 | -3.6048247E-06 | 6.3582772E-07 | -1.0451989E-07 | 6.1220687E-09 | 5.9628775E-10 |
| 24 | -6.0000054 | -8.780169E-06 | -6.0505629E-06 | 1.6900798E-06 | -2.8919028E-07 | -2.6754285E-08 | 7.9667492E-09 | -6.6697833E-11 |

| surface | A11 | A12 | A13 | A14 | A15 | A16 | A17 |
|---|---|---|---|---|---|---|---|
| 6 | 3.3170953E-13 | 6.7204285E-15 | -2.2365999E-15 | 6.6111688E-17 | 6.0538213E-19 | -1.4876276E-19 | 1.2015456E-20 |
| 7 | 4.3250021E-11 | -5.2012173E-12 | 2.3841617E-13 | -1.5647479E-15 | 2.7907429E-16 | -1.7472929E-17 | 1.4239894E-17 |
| 12 | 3.9564522E-11 | 3.3728684E-12 | 6.0134925E-14 | -1.9939214E-14 | -7.0304904E-15 | -1.5455879E-15 | 6.124114E-17 |
| 13 | 5.808012E-11 | 2.3354975E-12 | -2.5265167E-13 | -4.5567338E-14 | -5.7405417E-15 | -3.3556249E-16 | 5.616188E-17 |
| 14 | 1.0386794E-11 | 6.5630717E-15 | 5.9911585E-14 | -2.5718305E-14 | 3.9028504E-15 | -2.0578067E-16 | 5.2042266E-18 |
| 15 | -1.9092351E-11 | 1.19358E-12 | 5.6738802E-14 | -6.478267E-15 | 4.5027834E-15 | -5.7174237E-16 | -7.1984735E-18 |
| 23 | -4.7862189E-11 | -3.0995852E-11 | 2.2950849E-12 | -3.2322436E-13 | 1.5009711E-13 | -6.3528923E-15 | -1.9227931E-15 |
| 24 | -8.3333447E-11 | -1.0371763E-11 | 1.601067E-12 | 6.2700623E-14 | -3.6504276E-14 | 6.3517749E-15 | 6.2464889E-16 |

| surface | A18 | A19 | A20 |
|---|---|---|---|
| 6 | -3.4474889E-22 | 4.5315286E-23 | -2.3774436E-24 |
| 7 | -2.8503806E-18 | 1.2886851E-19 | 3.8939313E-22 |
| 12 | 2.3635195E-17 | 9.8870946E-19 | -2.1678024E-19 |
| 13 | 8.9924291E-18 | 8.0872066E-19 | -1.3296534E-19 |
| 14 | -3.4511211E-18 | 3.6749122E-19 | -6.5787211E-21 |
| 15 | 4.0442353E-18 | -3.406844E-19 | 1.9527554E-20 |
| 23 | 9.2519242E-17 | 3.8106195E-17 | -4.7470164E-18 |
| 24 | -9.7910245E-17 | -2.2378569E-17 | 2.4348194E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.5 | mm | 0.066 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
