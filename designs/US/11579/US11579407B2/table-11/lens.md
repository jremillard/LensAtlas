# Telephoto lens, 3 elements, 29.41 mm, f/3.54

- lens: US11579407B2/table-11
- source: US11579407B2
- example: Table 11, TABLE-US-00011 in text.md
- type: telephoto lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 29.41
- f_number: 3.54
- half_field_deg: 5.25
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Zhejiang Sunny Optical Co., Ltd. from the patent "Optical imaging lens
assembly". It has 3 elements and 4 aspheric surfaces. The focal length is 29.41 mm at f/3.54, with a
half field of 5.25 degrees.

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
- Half field: 5.25 degrees.
- Image: surface 10, plane.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 673.4361 | 0.3162 | 1.546 / 56.11 | element 1, asphere |
| 2 | -35.3159 | 0.5664 | air | asphere |
| 3 | infinity | 0.025 | air | stop |
| 4 | 4.4688 | 1.6015 | 1.666 / 20.40 | element 2, asphere |
| 5 | 2.9374 | 1.4988 | air | asphere |
| 6 | 9.3803 | 1.0921 | 1.642 / 60.20 | element 3 |
| 7 | 1000.0000 | 5.692 | air |  |
| 8 | infinity | 0.21 | 1.517 / 64.17 | filter or cover glass |
| 9 | infinity | 19.143442 | air |  |
| 10 | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -99 | 1.7881E-04 | 1.1728E-03 | -2.0013E-04 | 8.2713E-06 | 1.6728E-06 | -2.7633E-07 | 1.8031E-08 | -5.673E-10 | 7.0795E-12 |
| 2 | 58.5816 | 9.1936E-04 | 1.6321E-03 | -3.543E-04 | 3.325E-05 | -6.6698E-07 | -1.4724E-07 | 1.4092E-08 | -5.1236E-10 | 6.9254E-12 |
| 4 | -2.7574 | 1.969E-03 | 4.3563E-04 | -1.7686E-04 | 3.1568E-05 | -3.3279E-06 | 2.1598E-07 | -8.4587E-09 | 1.835E-10 | -1.6967E-12 |
| 5 | -0.9881 | -1.5624E-03 | 3.3826E-04 | -1.2803E-04 | 3.0433E-05 | -4.3993E-06 | 3.8571E-07 | -1.9995E-08 | 5.6328E-10 | -6.6506E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 29.41 | mm | 0.118 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The table prints 10.1999 for the last distance. There the rays do not meet: they come together
  19.1434 behind the last surface, and that distance is used here. The printed one may belong to
  another focus setting or be a misprint.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, none, 3, 4,
  5, 6, 7, 8.
