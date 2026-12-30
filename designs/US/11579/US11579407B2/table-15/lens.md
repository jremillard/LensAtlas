# Telephoto lens, 3 elements, 27.5 mm, f/3.54

- lens: US11579407B2/table-15
- source: US11579407B2
- example: Table 15, TABLE-US-00015 in text.md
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
| 1 | -42.3287 | 0.3 | 1.546 / 56.11 | element 1, asphere |
| 2 | -35.9095 | 2.5626 | air | asphere |
| 3 | infinity | 0.5878 | air | stop |
| 4 | -15.6105 | 1.0056 | 1.642 / 60.20 | element 2 |
| 5 | -7.3544 | 0.544 | air |  |
| 6 | -3.4382 | 0.3 | 1.666 / 20.40 | element 3, asphere |
| 7 | -3.8032 | 6.7086 | air | asphere |
| 8 | infinity | 0.21 | 1.517 / 64.17 | filter or cover glass |
| 9 | infinity | 21.098347 | air |  |
| 10 | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 91.9551 | 2.8027E-03 | 5.3619E-05 | -1.8042E-06 | -9.0637E-06 | 1.8296E-06 | -1.8261E-07 | 1.0492E-08 | -3.2298E-10 | 4.0706E-12 |
| 2 | 70.022 | 3.4584E-03 | 7.3345E-05 | -4.4813E-06 | -8.2862E-06 | 1.6042E-06 | -1.4955E-07 | 7.9861E-09 | -2.2634E-10 | 2.5801E-12 |
| 6 | -1.1705 | 5.0401E-03 | -1.5748E-04 | -1.8659E-05 | 2.4671E-06 | -1.6902E-07 | 7.7756E-09 | -1.775E-10 | 1.363E-12 | -6.6769E-15 |
| 7 | -4.2959 | -2.6146E-03 | 7.0185E-04 | -1.1784E-04 | 1.3131E-05 | -1.097E-06 | 6.6728E-08 | -2.6875E-09 | 6.3927E-11 | -6.8325E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 27.5 | mm | 0.11 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The table prints 11.2216 for the last distance. There the rays do not meet: they come together
  21.0983 behind the last surface, and that distance is used here. The printed one may belong to
  another focus setting or be a misprint.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, none, 3, 4,
  5, 6, 7, 8.
