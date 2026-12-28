# Zoom lens, 5 elements, 5.72 to 16.17 mm, f/3.89 to 5.75

- lens: US8917454B2/example-7
- source: US8917454B2
- example: Example 7, TABLE-US-00019 in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 5.72 to 16.17
- f_number: 3.89 to 5.75
- half_field_deg: 37.37 to 14.03
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has 5
elements and 6 aspheric surfaces. The focal length is 5.72 to 16.17 mm at f/3.89 to 5.75, with a
half field of 37.37 to 14.03 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d11 |
|---|---|---|---|---|---|
| 1 | 5.72 | 3.89 | 37.365 | 20 | 6.49 |
| 2 | 16.17 | 5.75 | 14.03 | 1.83 | 15.46 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -45.8176 | 1.1 | 1.53389 / 56 | element 1, asphere |
| 2 | 5.6 | 2.45 | air | asphere |
| 3 | 8.5623 | 1.55 | 1.63355 / 23.6 | element 2 |
| 4 | 13.702 | d4 | air | asphere |
| 5 | infinity | 0.4 | air | stop |
| 6 | 8.2531 | 2.03 | 1.53389 / 56 | element 3, asphere |
| 7 | -32.301 | 0.6 | air |  |
| 8 | 25.7176 | 0.8 | 1.63355 / 23.6 | element 4, asphere |
| 9 | 6.1403 | 0.5 | air | asphere |
| 10 | -237.3935 | 1.2 | 1.53389 / 56 | element 5 |
| 11 | -6.0684 | d11 | air |  |
| 12 | infinity | 0.8 | 1.5168 / 64.2 |  |
| 13 | infinity | 7.25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | -2.0811935 | 4.3272719E-03 | -4.2857861E-05 | 2.3062689E-04 | -1.8928364E-04 | 3.2687844E-05 | -1.0060948E-06 | -9.5335465E-08 |
| 2 | 0.0203659 | 5.4136153E-03 | 1.5082152E-04 | -3.2067687E-04 | 2.7760459E-04 | -1.1233959E-04 | 1.0797904E-06 | 3.6438306E-06 |
| 4 | -10.9999998 | -3.7249806E-04 | 3.4398311E-04 | -2.2042963E-04 | 1.8002703E-04 | -4.9608384E-05 | 2.2736031E-06 | 6.5195038E-07 |
| 6 | -10.999995 | -5.5332616E-04 | 1.8242776E-03 | -2.0928049E-04 | -6.7421392E-05 | -1.3914226E-04 | 1.9933839E-06 | 5.7023153E-05 |
| 8 | -9.971776 | 3.5991365E-03 | -6.3730419E-03 | 2.7081788E-03 | -6.7182605E-05 | -7.6057549E-05 | -2.9960225E-05 | -2.9594302E-05 |
| 9 | -8.5814454 | 3.0072551E-03 | -1.5107032E-03 | 1.583939E-03 | -1.5144796E-04 | 1.2336942E-05 | -1.5306404E-05 | -6.0435965E-05 |

| surface | A10 | A11 | A12 |
|---|---|---|---|
| 1 | 1.3286261E-08 | -3.8298597E-09 | 3.0048861E-10 |
| 2 | 3.2779959E-08 | -4.9795892E-08 | -2.7347167E-09 |
| 4 | -1.77142E-08 | -9.7665994E-09 | 4.9605321E-10 |
| 6 | -1.6279035E-05 | 0 | 0 |
| 8 | 1.6328799E-05 | 0 | 0 |
| 9 | 2.3527669E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.72 | mm | 0.0229 | printed | TABLE-US-00019 or the text next to it |
| f_2 | focal length | position 2 | 16.17 | mm | 0.0647 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
