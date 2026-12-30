# Telephoto lens, 3 elements, 27.5 mm, f/3.54

- lens: US11579407B2/table-13
- source: US11579407B2
- example: Table 13, TABLE-US-00013 in text.md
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
| 1 | -38.6435 | 0.3 | 1.546 / 56.11 | element 1, asphere |
| 2 | -43.4856 | 1.7757 | air | asphere |
| 3 | infinity | 0.7804 | air | stop |
| 4 | -12.5242 | 1.3734 | 1.642 / 60.20 | element 2 |
| 5 | -5.9793 | 0.7705 | air |  |
| 6 | -3.2305 | 0.3 | 1.666 / 20.40 | element 3, asphere |
| 7 | -3.7364 | 6.8432 | air | asphere |
| 8 | infinity | 0.21 | 1.517 / 64.17 | filter or cover glass |
| 9 | infinity | 21.364272 | air |  |
| 10 | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 79.9829 | 2.232E-03 | 5.851E-04 | -1.8398E-04 | 3.0833E-05 | -3.5575E-06 | 2.6401E-07 | -1.1763E-08 | 2.8675E-10 | -2.9497E-12 |
| 2 | 87.6556 | 2.9556E-03 | 6.4668E-04 | -1.9549E-04 | 3.3455E-05 | -3.9939E-06 | 3.0985E-07 | -1.4626E-08 | 3.8627E-10 | -4.4442E-12 |
| 6 | -1.1705 | 4.7735E-03 | 1.3814E-04 | -1.1915E-04 | 1.9149E-05 | -1.7254E-06 | 9.2408E-08 | -2.7768E-09 | 4.1044E-11 | -2.0168E-13 |
| 7 | -4.3213 | -3.0512E-03 | 1.0173E-03 | -2.0903E-04 | 2.6911E-05 | -2.2766E-06 | 1.2405E-07 | -4.1265E-09 | 7.5882E-11 | -5.852E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 27.5 | mm | 0.11 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The table prints 11.3562 for the last distance. There the rays do not meet: they come together
  21.3643 behind the last surface, and that distance is used here. The printed one may belong to
  another focus setting or be a misprint.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, none, 3, 4,
  5, 6, 7, 8.
