# Wide-angle lens, 11 elements, 7.104 mm, f/2.02

- lens: US7390098B2/table-13
- source: US7390098B2
- example: Table 13, TABLE-US-00013 in text.md
- type: wide-angle lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.104
- f_number: 2.02
- half_field_deg: 45
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Matsushita Electric Industrial Co., Ltd. from the patent "Projection lens, and
projection display apparatus and rear projection display apparatus using the projection lens". It
has 11 elements and 2 aspheric surfaces. The focal length is 7.104 mm at f/2.02, with a half field
of 45 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 45.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 82.588 | 3.5 | 1.49015 / 57.2 | element 1, asphere |
| 2 | 26.848 | 17.3 | air | asphere |
| 3 | -551.85 | 2 | 1.713 / 53.9 | element 2 |
| 4 | 19.76 | 38 | air |  |
| 5 | infinity | 20 | air |  |
| 6 | 42.88 | 3.2 | 1.80517 / 25.5 | element 3 |
| 7 | -5270 | 0.3 | air |  |
| 8 | 31.933 | 1.5 | 1.713 / 53.9 | element 4 |
| 9 | 18.141 | 10.1 | air |  |
| 10 | 21.577 | 3 | 1.64769 / 33.8 | element 5 |
| 11 | 36.52 | 5.5 | air |  |
| 12 | infinity | 8.6 | air | stop |
| 13 | -91.5 | 1.5 | 1.834 / 33.3 | element 6 |
| 14 | 26.351 | 5.5 | 1.48749 / 70.4 | element 7 |
| 15 | -44.091 | 0.3 | air |  |
| 16 | 112.115 | 1.5 | 1.80517 / 25.5 | element 8 |
| 17 | 24.69 | 6.5 | 1.5168 / 64.2 | element 9 |
| 18 | -56.75 | 0.3 | air |  |
| 19 | 34.91 | 6.5 | 1.497 / 81.6 | element 10 |
| 20 | -46.965 | 22 | air |  |
| 21 | 65 | 3.8 | 1.834 / 33.3 | element 11 |
| 22 | infinity | 12.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -8.44121 | 8.58356E-06 | -6.56373E-10 | -2.58456E-12 | 3.17977E-15 |
| 2 | -3.8704 | 2.22619E-05 | -1.56617E-08 | 9.58095E-12 | -1.54987E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.104 | mm | 0.0284 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  stop.
