# Telephoto lens, 3 elements, 28 mm, f/3.54

- lens: US11579407B2/table-7
- source: US11579407B2
- example: Table 7, TABLE-US-00007 in text.md
- type: telephoto lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 28
- f_number: 3.54
- half_field_deg: 5.55
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Zhejiang Sunny Optical Co., Ltd. from the patent "Optical imaging lens
assembly". It has 3 elements and 4 aspheric surfaces. The focal length is 28 mm at f/3.54, with a
half field of 5.55 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- F-number 3.54 (focal length divided by entrance pupil diameter).
- Half field: 5.55 degrees.
- Image: surface 10, plane.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -400.0000 | 0.3036 | 1.546 / 56.11 | element 1, asphere |
| 2 | -67.9552 | 0.6059 | air | asphere |
| 3 | infinity | 0.025 | air | stop |
| 4 | 4.9107 | 1.6697 | 1.666 / 20.40 | element 2, asphere |
| 5 | 3.3390 | 1.3206 | air | asphere |
| 6 | 13.8217 | 1.0753 | 1.642 / 60.20 | element 3 |
| 7 | -24.7424 | 5.6327 | air |  |
| 8 | infinity | 0.21 | 1.517 / 64.17 | filter or cover glass |
| 9 | infinity | 18.928588 | air |  |
| 10 | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 99 | 1.6821E-03 | 1.2718E-03 | -2.612E-04 | 1.7968E-05 | 9.4854E-07 | -2.6798E-07 | 2.0368E-08 | -7.1358E-10 | 9.816E-12 |
| 2 | 85.5331 | 1.2142E-03 | 2.036E-03 | -4.5553E-04 | 4.4506E-05 | -1.0599E-06 | -1.9979E-07 | 2.102E-08 | -8.3037E-10 | 1.2253E-11 |
| 4 | -3.63 | 5.8476E-04 | 6.7696E-04 | -2.0474E-04 | 3.2655E-05 | -3.2122E-06 | 1.9907E-07 | -7.5449E-09 | 1.5929E-10 | -1.4331E-12 |
| 5 | -1.0519 | -2.8827E-03 | 4.5462E-04 | -1.1102E-04 | 1.9721E-05 | -2.2707E-06 | 1.6422E-07 | -7.0722E-09 | 1.6144E-10 | -1.4389E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 28 | mm | 0.112 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The table prints 10.1406 for the last distance. There the rays do not meet: they come together
  18.9286 behind the last surface, and that distance is used here. The printed one may belong to
  another focus setting or be a misprint.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, none, 3, 4,
  5, 6, 7, 8.
