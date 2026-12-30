# Telephoto lens, 3 elements, 27.5 mm, f/3.54

- lens: US11579407B2/table-1
- source: US11579407B2
- example: Table 1, TABLE-US-00001 in text.md
- type: telephoto lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 27.5
- f_number: 3.54
- half_field_deg: 5.65
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Zhejiang Sunny Optical Co., Ltd. from the patent "Optical imaging lens
assembly". It has 3 elements and 4 aspheric surfaces. The focal length is 27.5 mm at f/3.54, with a
half field of 5.65 degrees.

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
- Half field: 5.65 degrees.
- Image: surface 10, plane.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.6788 | 1.0357 | 1.546 / 56.11 | element 1, asphere |
| 2 | -36.8444 | 0.619 | air | asphere |
| 3 | infinity | 0.0286 | air | stop |
| 4 | 4.0550 | 1.3161 | 1.666 / 20.40 | element 2, asphere |
| 5 | 2.6931 | 1.8386 | air | asphere |
| 6 | 26.5768 | 1.0355 | 1.642 / 60.20 | element 3 |
| 7 | -19.1283 | 5.0396 | air |  |
| 8 | infinity | 0.21 | 1.517 / 64.17 | filter or cover glass |
| 9 | infinity | 17.735698 | air |  |
| 10 | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 25.6401 | 3.5767E-03 | -6.4803E-05 | -1.439E-05 | 3.219E-06 | -3.1641E-07 | 1.6087E-08 | -3.553E-10 | -3.1181E-13 | 8.99E-14 |
| 2 | -95.131 | 5.9695E-03 | -1.4415E-04 | -4.3665E-05 | 1.1941E-05 | -1.4866E-06 | 1.0555E-07 | -4.343E-09 | 9.7517E-11 | -9.7195E-13 |
| 4 | -3.4588 | 3.0375E-03 | -2.0078E-04 | -3.3157E-05 | 1.1404E-05 | -1.5672E-06 | 1.2074E-07 | -5.3357E-09 | 1.2519E-10 | -1.2018E-12 |
| 5 | -1.1831 | -5.3202E-03 | 6.8665E-04 | -1.5604E-04 | 3.2836E-05 | -4.8406E-06 | 4.607E-07 | -2.6843E-08 | 8.6993E-10 | -1.2039E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 27.5 | mm | 0.11 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The table prints 9.5474 for the last distance. There the rays do not meet: they come together
  17.7357 behind the last surface, and that distance is used here. The printed one may belong to
  another focus setting or be a misprint.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, none, 3, 4,
  5, 6, 7, 8.
