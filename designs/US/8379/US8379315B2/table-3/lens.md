# Camera lens, 14 elements, 22.76 mm, f/3.54

- lens: US8379315B2/table-3
- source: US8379315B2
- example: TABLE-US-00003 in text.md
- type: camera lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 22.76
- f_number: 3.54
- half_field_deg: 11.22
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electronics Co., Ltd. from the patent "Teleconverter lens system and
photographing apparatus including the same". It has 14 elements and 6 aspheric surfaces. The focal
length is 22.76 mm at f/3.54, with a half field of 11.22 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- F-number 3.54 (focal length divided by entrance pupil diameter).
- Half field: 11.22 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 39.815 | 2 | 1.712 / 27.5 | element 1 |
| 2 | 28.709 | 11.16 | 1.883 / 40.8 | element 2 |
| 3 | 219.763 | 6.4 | air |  |
| 4 | -1348.208 | 0.5 | 1.828 / 35.9 | element 3 |
| 5 | 20.528 | 4.2 | 1.580 / 61.4 | element 4 |
| 6 | 34.213 | 4.2 | air |  |
| 7 | 30.553 | 0.9 | 1.923 / 20.8 | element 5 |
| 8 | 19.879 | 4.12 | 1.883 / 40.8 | element 6 |
| 9 | 149.576 | 11.35 | air |  |
| 10 | 199.982 | 1.25 | 1.805 / 40.9 | element 7, asphere |
| 11 | 6.170 | 3.8 | air | asphere |
| 12 | -27.391 | 0.6 | 1.883 / 40.8 | element 8 |
| 13 | 27.391 | 0.78 | air |  |
| 14 | 18.959 | 2.06 | 1.923 / 20.8 | element 9 |
| 15 | -79.126 | 1.56 | air |  |
| 16 | infinity | 0.5 | air | stop |
| 17 | 8.306 | 2.4 | 1.740 / 49.0 | element 10, asphere |
| 18 | -23.519 | 0.99 | air | asphere |
| 19 | 15.081 | 1.6 | 1.487 / 70.4 | element 11 |
| 20 | -28.768 | 0.5 | 1.847 / 23.7 | element 12 |
| 21 | 6.998 | 0.942 | air |  |
| 22 | -28.108 | 1.55 | 1.497 / 81.6 | element 13 |
| 23 | -7.455 | 8.1 | air |  |
| 24 | 11.079 | 1.9 | 1.805 / 40.9 | element 14, asphere |
| 25 | 20.770 | 5.2 | air | asphere |
| 26 | infinity | 0.3 | 1.517 / 64.1 | filter or cover glass |
| 27 | infinity | 0.3 | air |  |
| 28 | infinity | 0.5 | 1.517 / 64.1 | filter or cover glass |
| 29 | infinity | 0.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 1 | 5.453286E-05 | -1.446562E-06 | 1.340401E-08 | -4.558549E-11 |
| 11 | -0.252682 | 4.300082E-05 | 1.174841E-06 | -9.883407E-08 | -7.696357E-10 |
| 17 | -0.168485 | -1.546457E-04 | 2.409356E-06 | -4.319453E-08 | 0 |
| 18 | -0.234634 | 2.984024E-04 | 2.96702E-07 | -2.766867E-08 | 0 |
| 24 | 0.145844 | -7.035462E-05 | 2.048205E-06 | -2.05324E-08 | 0 |
| 25 | -0.912171 | -1.587416E-05 | 1.665169E-06 | -1.645959E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 22.76 | mm | 0.0935 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
