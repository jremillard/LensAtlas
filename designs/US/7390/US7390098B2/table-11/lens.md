# Wide-angle lens, 11 elements, 7.098 mm, f/2.03

- lens: US7390098B2/table-11
- source: US7390098B2
- example: Table 11, TABLE-US-00011 in text.md
- type: wide-angle lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.098
- f_number: 2.03
- half_field_deg: 45
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Matsushita Electric Industrial Co., Ltd. from the patent "Projection lens, and
projection display apparatus and rear projection display apparatus using the projection lens". It
has 11 elements and 2 aspheric surfaces. The focal length is 7.098 mm at f/2.03, with a half field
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
| 1 | 403.546 | 3.7 | 1.49015 / 57.2 | element 1, asphere |
| 2 | 36.117 | 16.389 | air | asphere |
| 3 | -193.196 | 2 | 1.713 / 53.9 | element 2 |
| 4 | 20.074 | 40 | air |  |
| 5 | infinity | 25 | air |  |
| 6 | 58.596 | 3.1 | 1.80517 / 25.5 | element 3 |
| 7 | -657.064 | 0.3 | air |  |
| 8 | 31.487 | 1.7 | 1.713 / 53.9 | element 4 |
| 9 | 20.668 | 10.041 | air |  |
| 10 | 22.355 | 2.5 | 1.62004 / 36.3 | element 5 |
| 11 | 46.72 | 6.5 | air |  |
| 12 | infinity | 8.346 | air | stop |
| 13 | -66.952 | 1.5 | 1.834 / 33.3 | element 6 |
| 14 | 25.832 | 5 | 1.48749 / 70.4 | element 7 |
| 15 | -42.734 | 0.3 | air |  |
| 16 | 96.259 | 1.5 | 1.80517 / 25.5 | element 8 |
| 17 | 24.575 | 6 | 1.5168 / 64.2 | element 9 |
| 18 | -62.896 | 0.3 | air |  |
| 19 | 34.931 | 6 | 1.497 / 81.6 | element 10 |
| 20 | -52.426 | 25 | air |  |
| 21 | 65 | 3.8 | 1.834 / 33.3 | element 11 |
| 22 | infinity | 10.485 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.47367E-05 | -9.66061E-09 | 3.50758E-12 | 1.01123E-15 |
| 2 | -7.95748 | 2.47708E-05 | -1.08407E-08 | -1.84706E-11 | 9.07824E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.098 | mm | 0.0284 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  stop.
