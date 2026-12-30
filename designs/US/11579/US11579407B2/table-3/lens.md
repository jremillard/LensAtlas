# Telephoto lens, 3 elements, 26.9 mm, f/3.54

- lens: US11579407B2/table-3
- source: US11579407B2
- example: Table 3, TABLE-US-00003 in text.md
- type: telephoto lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 26.9
- f_number: 3.54
- half_field_deg: 5.75
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Zhejiang Sunny Optical Co., Ltd. from the patent "Optical imaging lens
assembly". It has 3 elements and 4 aspheric surfaces. The focal length is 26.9 mm at f/3.54, with a
half field of 5.75 degrees.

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
- Half field: 5.75 degrees.
- Image: surface 10, plane.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 101.8172 | 0.3005 | 1.546 / 56.11 | element 1, asphere |
| 2 | 85.7220 | 0.7787 | air | asphere |
| 3 | infinity | 0.025 | air | stop |
| 4 | 4.3729 | 1.5809 | 1.666 / 20.40 | element 2, asphere |
| 5 | 3.0136 | 1.3423 | air | asphere |
| 6 | 11.5728 | 1.1726 | 1.642 / 60.20 | element 3 |
| 7 | -23.2066 | 5.4436 | air |  |
| 8 | infinity | 0.21 | 1.517 / 64.17 | filter or cover glass |
| 9 | infinity | 18.554585 | air |  |
| 10 | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -8.1729 | 1.3608E-03 | 1.8347E-03 | -4.797E-04 | 6.1214E-05 | -3.9533E-06 | 5.9751E-08 | 7.96E-09 | -4.8566E-10 | 8.6156E-12 |
| 2 | -99 | 4.2261E-04 | 2.7887E-03 | -7.2733E-04 | 9.7176E-05 | -6.8477E-06 | 1.6271E-07 | 9.2346E-09 | -7.0099E-10 | 1.3418E-11 |
| 4 | -3.4073 | 6.9822E-04 | 8.0484E-04 | -2.5955E-04 | 4.4356E-05 | -4.6927E-06 | 3.1583E-07 | -1.3172E-08 | 3.1023E-10 | -3.154E-12 |
| 5 | -1.0743 | -3.3872E-03 | 6.7372E-04 | -2.0064E-04 | 4.1011E-05 | -5.3866E-06 | 4.54E-07 | -2.374E-08 | 6.9948E-10 | -8.8617E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 26.9 | mm | 0.108 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The table prints 9.9514 for the last distance. There the rays do not meet: they come together
  18.5546 behind the last surface, and that distance is used here. The printed one may belong to
  another focus setting or be a misprint.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, none, 3, 4,
  5, 6, 7, 8.
