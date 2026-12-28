# Zoom lens, 5 elements, 6.96 to 19.69 mm, f/4.05 to 6.22

- lens: US8917454B2/example-1
- source: US8917454B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 6.96 to 19.69
- f_number: 4.05 to 6.22
- half_field_deg: 32.77 to 11.75
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has 5
elements and 8 aspheric surfaces. The focal length is 6.96 to 19.69 mm at f/4.05 to 6.22, with a
half field of 32.77 to 11.75 degrees. The table gives 2 positions.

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
| 1 | 6.96 | 4.05 | 32.765 | 19.18 | 7.8 |
| 2 | 19.69 | 6.22 | 11.75 | 2.05 | 20.28 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -45.7782 | 1.5 | 1.53389 / 56 | element 1, asphere |
| 2 | 5.6 | 2.6 | air | asphere |
| 3 | 9.3453 | 2 | 1.63355 / 23.6 | element 2 |
| 4 | 15.9288 | d4 | air | asphere |
| 5 | infinity | 0.4 | air | stop |
| 6 | 7.6622 | 2.8 | 1.53389 / 56 | element 3, asphere |
| 7 | -11.1702 | 0.23 | air |  |
| 8 | -93.6 | 0.8 | 1.63355 / 23.6 | element 4, asphere |
| 9 | 10 | 2.76 | air | asphere |
| 10 | -14.0449 | 1.3 | 1.53389 / 56 | element 5, asphere |
| 11 | -7.5692 | d11 | air | asphere |
| 12 | infinity | 0.8 | 1.5168 / 64.2 |  |
| 13 | infinity | 6.81 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | -8.1226025 | 2.8527533E-03 | -4.1473757E-04 | 1.1199128E-04 | 2.3620192E-05 | -1.2231466E-05 | -1.5116175E-06 | 6.9957609E-07 |
| 2 | -0.3804248 | 1.3047539E-03 | 1.9281865E-03 | -1.1017867E-03 | 4.1238273E-04 | -6.2883982E-05 | -2.2860711E-06 | 7.0291982E-07 |
| 4 | -0.9544247 | 8.2616248E-05 | -6.5096304E-04 | 3.9845953E-04 | -1.252073E-04 | 4.5479129E-06 | 3.9213839E-06 | -2.360496E-07 |
| 6 | -7.3422506 | -7.0098873E-04 | 2.9006712E-03 | -1.2675233E-03 | 2.8848355E-04 | 4.0291067E-05 | -8.9289567E-06 | -1.3182102E-05 |
| 8 | -10.9709349 | 3.6107114E-03 | -1.2306536E-03 | 9.4348643E-04 | -4.25787E-04 | -1.3836334E-04 | 1.2562966E-05 | 3.7573813E-05 |
| 9 | -2.3798846 | 3.8373369E-03 | 7.4428967E-04 | 1.8179553E-04 | -5.1888543E-04 | -5.9873513E-05 | 2.7863066E-05 | 1.9831185E-05 |
| 10 | -1.5982977 | 3.1690869E-03 | -1.1018539E-04 | -2.5170759E-04 | -1.3571412E-05 | -1.2394601E-05 | -3.2572811E-06 | -3.7427885E-06 |
| 11 | -2.4767948 | 2.8761485E-03 | -1.4342275E-03 | 1.3243839E-04 | 3.9758109E-06 | -2.1589979E-05 | -5.7942241E-06 | 1.5121874E-06 |

| surface | A10 | A11 | A12 |
|---|---|---|---|
| 1 | 1.7009286E-08 | -1.8368261E-08 | 1.287568E-09 |
| 2 | 7.4810093E-08 | 1.581769E-08 | -4.6616729E-09 |
| 4 | -5.0184152E-08 | -9.199882E-09 | 2.1005738E-09 |
| 6 | 3.1220073E-06 | 0 | 0 |
| 8 | -6.6154532E-06 | 0 | 0 |
| 9 | -1.9975453E-06 | 0 | 0 |
| 10 | 4.1063227E-06 | 0 | 0 |
| 11 | 1.4766951E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.96 | mm | 0.0278 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 19.69 | mm | 0.0788 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
